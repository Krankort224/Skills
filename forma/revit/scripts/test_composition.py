"""Offline composition of the canonical Revit block fences."""
import unittest

import check_library
from compose_smoke import ROOT

from test_core_blocks import Id, Obj, Type, load
from test_mep_blocks import block


def xyz(x, y, z):
    return Obj(X=x, Y=y, Z=z)


class Connector(Obj):
    def __init__(self, owner, ident):
        super().__init__(Owner=owner, Id=ident, ConnectorType='End',
                         Domain='DomainHvac', Origin=xyz(0, 0, 0),
                         CoordinateSystem=Obj(BasisX=xyz(0, 1, 0),
                                              BasisY=xyz(-1, 0, 0),
                                              BasisZ=xyz(0, 0, 1)),
                         Shape='Rectangular', Width=400 / 304.8, Height=250 / 304.8,
                         MEPSystem=Obj(Id=Id(101)), AllRefs=[])

    @property
    def IsConnected(self):
        return bool(self.AllRefs)

    def IsConnectedTo(self, other):
        return other in self.AllRefs


class Network:
    def __init__(self, links, connector_class=Connector):
        self.api = Obj(ConnectorType=Obj(End='End'), Domain=Obj(DomainHvac='DomainHvac'),
                       MEPSystem=Type)
        self.document = Obj()
        self.owners = {}
        self.ports = {}
        for left, right in links:
            one = self.add_port(*left, connector_class=connector_class)
            two = self.add_port(*right, connector_class=connector_class)
            one.AllRefs.append(two)
            two.AllRefs.append(one)

    def add_port(self, owner_id, connector_id, connector_class=Connector):
        key = owner_id, connector_id
        if key not in self.ports:
            if owner_id not in self.owners:
                self.owners[owner_id] = Obj(Id=Id(owner_id), Document=self.document,
                                            ConnectorManager=Obj(Connectors=[]))
            owner = self.owners[owner_id]
            connector = connector_class(owner, connector_id)
            owner.ConnectorManager.Connectors.append(connector)
            self.ports[key] = connector
        return self.ports[key]


def passage(left, right, **extra):
    return dict(extra, **{'from': left, 'to': right,
                          'provenance': 'declared_internal_passage'})


class CatalogTests(unittest.TestCase):
    def test_canonical_catalog_matches_contracts(self):
        result = check_library.validate(ROOT, catalog_mode=True)
        self.assertTrue(result['valid'], result['errors'])
        self.assertEqual(check_library.catalog(result['blocks']),
                         (ROOT / 'assets/blocks/catalog.md').read_text(encoding='utf-8'))


class PortCompositionTests(unittest.TestCase):
    def setUp(self):
        self.connectors = load('physical-connectors')
        self.walk = load('bounded-graph')['bounded_graph']
        self.compose = self.connectors['compose_port_graph']
        self.compare = self.connectors['compare_physical_pairs']

    def capture(self, network, scope=None):
        owners = list(network.owners.values()) if scope is None else scope
        return self.connectors['physical_hvac_graph'](owners, 'd', network.api)

    def reached(self, snapshot):
        walk = self.walk(snapshot['edges'], {'root': ['d:0:1']})
        self.assertFalse(walk['truncated'])
        return set(walk['nodes'])

    def test_explicit_passage_connects_the_two_physical_joints(self):
        snapshot = self.capture(Network([((0, 1), (1, 1)), ((1, 2), (2, 1))]))
        self.assertEqual(self.reached(snapshot), {'d:0:1', 'd:1:1'})
        composed = self.compose(snapshot, [passage('d:1:1', 'd:1:2', evidence='straight duct')])
        self.assertEqual(self.reached(composed), {'d:0:1', 'd:1:1', 'd:1:2', 'd:2:1'})
        self.assertEqual([e['provenance'] for e in composed['edges']],
                         ['physical_is_connected_to'] * 2 + ['declared_internal_passage'])
        self.assertEqual(len(snapshot['edges']), 2)

    def test_two_circuits_on_one_owner_and_invalid_declarations(self):
        network = Network([((0, 1), (1, 1)), ((1, 2), (2, 1)),
                           ((1, 3), (3, 1)), ((1, 4), (4, 1))])
        self.assertTrue(all(row.MEPSystem.Id.IntegerValue == 101 for row in network.ports.values()))
        snapshot = self.capture(network)
        first = passage('d:1:1', 'd:1:2')
        second = passage('d:1:3', 'd:1:4')
        composed = self.compose(snapshot, [first, second])
        self.assertIn('d:2:1', self.reached(composed))
        self.assertNotIn('d:3:1', self.reached(composed))
        self.assertNotIn('d:4:1', self.reached(composed))
        for invalid in (passage('d:1:1', 'd:2:1'), passage('d:1:1', 'd:1:1'),
                        passage('d:1:1', 'd:1:99'), passage('d:1:2', 'd:1:1'),
                        passage('d:1:3', 'd:1:4', id=snapshot['edges'][0]['id']),
                        dict(second, provenance='system_membership')):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                self.compose(snapshot, [first, invalid])

    def test_branch_swap_changes_exact_pairs_with_same_reachability(self):
        trunk = ((0, 1), (1, 1))
        before = self.capture(Network([trunk, ((1, 2), (2, 1)), ((1, 3), (3, 1))]))
        after = self.capture(Network([trunk, ((1, 2), (3, 1)), ((1, 3), (2, 1))]))
        junction = [passage('d:1:1', 'd:1:2'), passage('d:1:1', 'd:1:3')]
        left = self.compose(before, junction)
        right = self.compose(after, junction)
        self.assertEqual(self.reached(left), self.reached(right))
        self.assertEqual(self.compare(left, right), {
            'added': [('d:1:2', 'd:3:1'), ('d:1:3', 'd:2:1')],
            'removed': [('d:1:2', 'd:2:1'), ('d:1:3', 'd:3:1')],
            'complete': True})
        self.assertFalse(self.compare(left, dict(right, topology_complete=False))['complete'])

    def test_scope_changes_do_not_create_or_remove_joints(self):
        network = Network([((1, 1), (2, 1)), ((2, 2), (3, 1))])
        whole = self.capture(network)
        part = self.capture(network, [network.owners[1]])
        empty = {'added': [], 'removed': [], 'complete': True}
        self.assertEqual(self.compare(whole, whole), empty)
        self.assertEqual(self.compare(part, part), empty)
        hidden = [('d:2:2', 'd:3:1')]
        self.assertEqual(self.compare(whole, part), dict(empty, complete=False, unverified_before=hidden))
        self.assertEqual(self.compare(part, whole), dict(empty, complete=False, unverified_after=hidden))
        other = self.connectors['physical_hvac_graph'](network.owners.values(), 'other', network.api)
        for after in (other, dict(whole, document_key=None)):
            delta = self.compare(whole, after)
            self.assertFalse(delta['complete'] or delta['added'] or delta['removed'])
            self.assertEqual(len(delta['unverified_before']), 2)
            self.assertEqual(len(delta['unverified_after']), 2)

    def test_replacements_and_genuine_disconnection(self):
        old = self.capture(Network([((1, 1), (2, 1))]))
        replaced = self.capture(Network([((1, 1), (3, 2))]))
        unknown = self.compare(old, replaced)
        self.assertFalse(unknown['complete'] or unknown['added'] or unknown['removed'])
        self.assertEqual(unknown['unverified_before'], [('d:1:1', 'd:2:1')])
        self.assertEqual(unknown['unverified_after'], [('d:1:1', 'd:3:2')])
        mapping = {'d:2:1': 'd:3:2'}
        self.assertEqual(self.compare(old, replaced, mapping),
                         {'added': [], 'removed': [], 'complete': True})
        for invalid in ({'d:2:1': 'd:1:1'}, {'d:2:1': 'd:3:3'}, {'d:5:1': 'd:3:2'}):
            with self.assertRaises(ValueError):
                self.compare(old, replaced, invalid)
        network = Network([])
        network.add_port(1, 1)
        network.add_port(2, 1)
        disconnected = self.capture(network)
        pair = [('d:1:1', 'd:2:1')]
        self.assertEqual(self.compare(old, disconnected), {'added': [], 'removed': pair, 'complete': True})
        self.assertEqual(self.compare(disconnected, old), {'added': pair, 'removed': [], 'complete': True})
        incomplete = self.compare(old, dict(disconnected, topology_complete=False))
        self.assertFalse(incomplete['complete'] or incomplete['removed'])
        self.assertEqual(incomplete['unverified_before'], pair)

    def test_snapshot_axes_native_dimensions_and_boundary(self):
        network = Network([((0, 1), (1, 1))])
        other = network.ports[1, 1]
        other.Width, other.Height = other.Height, other.Width
        other.CoordinateSystem = Obj(BasisX=xyz(1, 0, 0), BasisY=xyz(0, -1, 0),
                                     BasisZ=xyz(0, 0, -1))
        snapshot = self.capture(network, [network.owners[0]])
        self.assertTrue(snapshot['complete'])
        self.assertTrue(snapshot['topology_complete'])
        self.assertEqual(snapshot['warnings'], [])
        local, external = snapshot['ports']
        self.assertEqual(local['basis_x'], (0, 1, 0))
        self.assertEqual(local['basis_y'], (-1, 0, 0))
        self.assertEqual(local['basis_z'], local['direction'])
        self.assertEqual(local['system_id'], 101)
        self.assertTrue(local['references_read'])
        self.assertFalse(external['in_scope'])
        self.assertFalse(external['references_read'])
        self.assertEqual(external['physical_neighbors'], [local['id']])
        self.assertEqual(external['connection_state'], 'connected')
        records = [dict(id=p['id'], shape=p['shape'], width_mm=p['width'] * 304.8,
                        height_mm=p['height'] * 304.8) for p in snapshot['ports']]
        signatures = block('connector-size-signature')['size_signatures']
        self.assertEqual(len(signatures(records)['signatures']), 1)
        self.assertEqual(len(signatures(records, preserve_axes=True)['signatures']), 2)
        self.assertEqual(abs(sum(a * b for a, b in zip(local['basis_x'], external['basis_y']))), 1)

    def test_missing_profile_reads_are_distinct_from_missing_joints(self):
        class BrokenWidth(Connector):
            @property
            def Width(self):
                raise RuntimeError('Width unavailable')

        network = Network([((0, 1), (1, 1))], BrokenWidth)
        snapshot = self.capture(network)
        self.assertTrue(snapshot['topology_complete'])
        self.assertFalse(snapshot['complete'])
        port = snapshot['ports'][0]
        self.assertIn('width', port['read_issues'])
        self.assertIsNone(port['width'])
        self.assertEqual(port['connection_state'], 'connected')

    def test_incomplete_reference_or_state_read_does_not_report_open(self):
        class UnknownState(Connector):
            IsConnected = None

        network = Network([])
        open_port = network.add_port(0, 1)
        open_port.MEPSystem = None
        broken = network.add_port(0, 2)
        broken.AllRefs = None
        network.add_port(0, 3, connector_class=UnknownState)
        snapshot = self.capture(network)
        self.assertFalse(snapshot['topology_complete'])
        opened, failed, unknown = snapshot['ports']
        self.assertEqual(opened['connection_state'], 'open')
        self.assertIsNone(opened['system_id'])
        self.assertNotIn('system_id', opened['read_issues'])
        self.assertFalse(failed['references_read'])
        self.assertEqual(failed['connection_state'], 'unresolved')
        self.assertIsNone(unknown['is_connected'])
        self.assertEqual(unknown['connection_state'], 'unresolved')

    def test_equally_plausible_replacements_remain_ambiguous(self):
        pick = block('positional-resolution')['resolve_position']
        target = dict(point_mm=[0, 0, 0], family='A', type='B', system='S',
                      size_mm=[400, 250])
        answer = pick(target, [dict(target, id=1), dict(target, id=2)])
        self.assertEqual(answer['status'], 'AMBIGUOUS')


class ParameterCompositionTests(unittest.TestCase):
    def setUp(self):
        functions = load('parameter-access')
        self.resolve = functions['resolve_parameter']
        self.read = functions['read_parameter']
        self.prepare = functions['prepare_parameter_write']
        self.apply = functions['apply_parameter_write']

    def test_stale_value_and_rebound_type_do_not_call_setter(self):
        calls = []
        param = Obj(Id=Id(11), IsReadOnly=False, StorageType='Integer',
                    Set=lambda value: calls.append(value))
        param.value = 5
        param.AsInteger = lambda: param.value
        doc = Obj(IsModifiable=True)
        original = Type(1)
        replacement = Type(2)
        for candidate in (original, replacement):
            candidate.Document = doc
            candidate.GetParameters = lambda name: [param]
        element = Obj(Document=doc, GetTypeId=lambda: element.type_id)
        element.type_id = original.Id
        doc.GetElement = lambda ident: {1: original, 2: replacement}[ident.IntegerValue]
        resolved = self.resolve(doc, element, 'type', {'kind': 'name', 'value': 'x'},
                                Obj(ElementType=Type))
        plan = self.prepare(resolved, 8)
        param.value = 6
        self.assertEqual(self.apply(plan)['status'], 'stale_plan')
        param.value = 5
        element.type_id = replacement.Id
        self.assertEqual(self.apply(plan)['status'], 'stale_plan')
        self.assertEqual(calls, [])

    def test_exact_native_element_id_and_failed_setter_result(self):
        class WideId:
            def __init__(self, value):
                self.Value = value

            @property
            def IntegerValue(self):
                raise OverflowError('64-bit IDs must use Value')

        param = Obj(IsReadOnly=False, StorageType='ElementId', value=WideId(2 ** 60))
        param.AsElementId = lambda: param.value
        def reject_after_setting(value):
            param.value = value
            return False
        param.Set = reject_after_setting
        doc = Obj(IsModifiable=True)
        elem = Obj(Document=doc, GetParameters=lambda name: [param])
        resolved = self.resolve(doc, elem, 'instance', {'kind': 'name', 'value': 'x'},
                                Obj(ElementType=Type, ElementId=WideId))
        with self.assertRaises(ValueError):
            self.prepare(resolved, 1.25)
        receipt = self.apply(self.prepare(resolved, 2 ** 60 + 1))
        self.assertEqual(receipt['status'], 'verification_failed')
        self.assertTrue(receipt['changed'])
        self.assertEqual(receipt['readback'], 2 ** 60 + 1)


if __name__ == '__main__':
    unittest.main()
