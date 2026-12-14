# Verified physical HVAC connectors

## Contents

- [Contract](#contract)
- [Purpose](#purpose)
- [Inputs and outputs](#inputs-and-outputs)
- [Implementation](#implementation)
- [Adaptation and limits](#adaptation-and-limits)
- [Verification](#verification)
- [Provenance](#provenance)

## Contract

| Field | Value |
|---|---|
| id | physical-connectors |
| group | core |
| status | reviewed |
| runtime | Revit 2022 / Dynamo 2.12 / IronPython 2.7; Python 3 with compatible Revit host |
| verification | offline |
| dependencies | none |
| mutation | read-only |
| purpose | Extract HVAC contacts and join passages |
| result | Port graph and pair changes |
| transaction | None |

## Purpose

Capture HVAC port geometry and reciprocal physical joints from MEPCurve or family MEPModel connectors. Use explicit internal passages to compose a traversable network and compare direct physical pairs across snapshots.

## Inputs and outputs

- `physical_hvac_graph(elements, document_key, api=None)` returns `ports`, `edges`, `warnings`, `topology_complete` and `complete`. Each port has a `document:owner:connector` key, `origin`, connector axes `basis_x`, `basis_y`, `basis_z` (`direction` is the same value as `basis_z`), `shape`, `radius` or `width` and `height`, and `system_id` if assigned. A successful null system read gives `None` and no issue. Unavailable fields give `None` and a `read_issues` entry. Lengths use Revit internal feet, points and axes use the supplied document's coordinates, and axis vectors are unitless.
- Each edge is an undirected pair with `physical_is_connected_to` provenance. External reference ports are included and can be identified by `in_scope=False`. Each port records `references_read`, verified `physical_neighbors`, the native `is_connected` flag (or `None` if unreadable), and `connection_state` of `connected`, `open` or `unresolved`. A verified neighbor establishes `connected`. Classify a port as `open` only after a complete, in-scope reference read and native disconnection. `topology_complete` covers the supplied scope only. `warnings` describe topology read failures or inconsistencies. `complete` additionally requires readable snapshot fields for captured ports.
- `compose_port_graph(snapshot, internal_passages)` adds caller-declared intra-element routes to a copy of the supplied snapshot. Each declaration gives `from`, `to`, `provenance='declared_internal_passage'` and optionally `id`, `evidence` or a Boolean `directed` flag. The endpoints must be distinct known ports on the same owner and document. Duplicate pairs, duplicate edge IDs, unknown endpoints and cross-owner passages raise `ValueError`. Supply only passages supported by known duct/fitting geometry or verified family port roles. Pass the result's `edges` to [bounded-graph](bounded-graph.md).
- `compare_physical_pairs(before, after)` returns `added` and `removed` sorted endpoint pairs and `complete` based on both snapshots' topology completeness. It compares exact keys and disregards internal passages. For replacement elements, use the caller's explicit old-to-new endpoint correspondence when interpreting the delta.

## Implementation

```python
# -*- coding: utf-8 -*-
import math

try:
    _port_graph_text_types = (basestring,)
except NameError:
    _port_graph_text_types = (str,)


def physical_hvac_graph(elements, document_key, api=None):
    if api is None:
        import Autodesk.Revit.DB as api
    if not document_key:
        raise ValueError('document_key is required')
    elements = list(elements)
    source_document = elements[0].Document if elements else None
    if elements and source_document is None:
        raise ValueError('Actual source Document is required')
    if any(element.Document != source_document for element in elements):
        raise ValueError('Supplied elements must share one actual Document')
    ports, edges, warnings = {}, {}, []
    allowed = [getattr(api.ConnectorType, name, None)
               for name in ('End', 'Curve', 'Physical')]
    allowed = [value for value in allowed if value is not None]

    def eid(value):
        if hasattr(value, 'Value'):
            return int(value.Value)
        if hasattr(value, 'IntegerValue'):
            return int(value.IntegerValue)
        raise ValueError('Native ID has no Value or IntegerValue')

    def finite(value):
        number = float(value)
        if math.isnan(number) or math.isinf(number):
            raise ValueError('Nonfinite connector geometry')
        return number

    def xyz(value):
        return (finite(value.X), finite(value.Y), finite(value.Z))

    def dimension(value):
        number = finite(value)
        if number <= 0:
            raise ValueError('Expected a positive profile dimension')
        return number

    def connection_flag(value):
        if value is None:
            raise ValueError('Connection state unavailable')
        return bool(value)

    def read_field(row, name, reader):
        try:
            row[name] = reader()
        except Exception as error:
            row[name] = None
            row['read_issues'][name] = str(error)

    def physical(connector):
        return (connector.Domain == api.Domain.DomainHvac and
                connector.ConnectorType in allowed and
                not isinstance(connector.Owner, api.MEPSystem))

    def system_id(connector):
        system = connector.MEPSystem
        if system is None:
            return None
        ident = eid(system.Id)
        if ident < 0:
            raise ValueError('Invalid MEP system ID')
        return ident

    def port_key(connector):
        owner = connector.Owner
        if owner.Document != source_document:
            raise ValueError('Reference owner belongs to another document')
        owner_id = eid(owner.Id)
        connector_id = int(connector.Id)
        if owner_id < 0 or connector_id < 0:
            raise ValueError('Port identity unavailable')
        key = '%s:%s:%s' % (document_key, owner_id, connector_id)
        if key not in ports:
            row = {'id': key, 'owner_id': owner_id,
                   'connector_id': connector_id,
                   'domain': str(connector.Domain),
                   'connector_type': str(connector.ConnectorType),
                   'in_scope': False, 'references_read': False,
                   'physical_neighbors': [], 'read_issues': {},
                   'radius': None, 'width': None, 'height': None}
            read_field(row, 'origin', lambda: xyz(connector.Origin))
            read_field(row, 'is_connected', lambda: connection_flag(connector.IsConnected))
            read_field(row, 'shape', lambda: str(connector.Shape))
            if row['shape'] == 'Round':
                read_field(row, 'radius', lambda: dimension(connector.Radius))
            elif row['shape'] == 'Rectangular':
                read_field(row, 'width', lambda: dimension(connector.Width))
                read_field(row, 'height', lambda: dimension(connector.Height))
            elif row['shape'] is not None:
                row['read_issues']['shape'] = 'Unsupported profile: %s' % row['shape']
            for axis in ('X', 'Y', 'Z'):
                read_field(row, 'basis_' + axis.lower(),
                           lambda: xyz(getattr(connector.CoordinateSystem, 'Basis' + axis)))
            row['direction'] = row['basis_z']
            read_field(row, 'system_id', lambda: system_id(connector))
            ports[key] = row
        return key

    def read_references(connector, source):
        row = ports[source]
        clean = True
        for other in connector.AllRefs:
            try:
                if not physical(other):
                    continue
                if other.Owner.Document != source_document:
                    raise ValueError('Reference owner belongs to another document')
                if eid(other.Owner.Id) == row['owner_id']:
                    continue
                forward = connection_flag(connector.IsConnectedTo(other))
                reverse = connection_flag(other.IsConnectedTo(connector))
                if forward != reverse:
                    raise ValueError('Nonreciprocal IsConnectedTo result')
                if forward:
                    target = port_key(other)
                    pair = tuple(sorted((source, target)))
                    edges[pair] = {'id': '|'.join(pair),
                                   'from': pair[0], 'to': pair[1],
                                   'directed': False,
                                   'provenance': 'physical_is_connected_to'}
            except Exception as error:
                warnings.append('connector-ref-read %s: %s' % (source, error))
                clean = False
        row['references_read'] = row['references_read'] or clean

    for element in elements:
        try:
            manager = getattr(element, 'ConnectorManager', None)
            if manager is None:
                model = getattr(element, 'MEPModel', None)
                manager = getattr(model, 'ConnectorManager', None)
            if manager is None:
                warnings.append('no_connector_manager: %s' % eid(element.Id))
                continue
            for connector in manager.Connectors:
                try:
                    if not physical(connector):
                        continue
                except Exception as error:
                    warnings.append('connector-filter-read: %s' % error)
                    continue
                try:
                    source = port_key(connector)
                    row = ports[source]
                    row['in_scope'] = True
                    if row['owner_id'] != eid(element.Id):
                        raise ValueError('Connector manager returned a different owner')
                    read_references(connector, source)
                except Exception as error:
                    warnings.append('connector_read: %s' % error)
        except Exception as error:
            warnings.append('connector_read: %s' % error)
    for left, right in sorted(edges):
        ports[left]['physical_neighbors'].append(right)
        ports[right]['physical_neighbors'].append(left)
    for row in ports.values():
        connected = row['is_connected']
        if row['physical_neighbors']:
            row['connection_state'] = 'connected'
            if connected is False:
                warnings.append('connector-state-inconsistent: %s' % row['id'])
        elif connected is False and row['references_read']:
            row['connection_state'] = 'open'
        else:
            row['connection_state'] = 'unresolved'
            if row['in_scope']:
                warnings.append('connector-state-unresolved: %s' % row['id'])
        if connected is None:
            warnings.append('connector-state-unreadable %s: %s' %
                            (row['id'], row['read_issues']['is_connected']))
    return {'ports': [ports[key] for key in sorted(ports)],
            'edges': [edges[key] for key in sorted(edges)],
            'warnings': warnings, 'topology_complete': not warnings,
            'complete': not warnings and all(not row['read_issues'] for row in ports.values())}


def _port_graph_owners(snapshot):
    owners = {}
    for port in snapshot['ports']:
        key = port['id']
        if not isinstance(key, _port_graph_text_types):
            raise ValueError('Port identity must be text')
        parts = key.rsplit(':', 2)
        if (len(parts) != 3 or not parts[0] or parts[1:] !=
                [str(port['owner_id']), str(port['connector_id'])]):
            raise ValueError('Invalid port identity: %s' % key)
        if key in owners:
            raise ValueError('Duplicate port identity: %s' % key)
        owners[key] = tuple(parts[:2])
    return owners


def _port_graph_pair(edge, owners, internal):
    left, right = edge.get('from'), edge.get('to')
    if not all(isinstance(port, _port_graph_text_types) for port in (left, right)):
        raise ValueError('Port endpoints must be text identifiers')
    if left not in owners or right not in owners or left == right:
        raise ValueError('Expected distinct, known port endpoints')
    if owners[left][0] != owners[right][0] or ((owners[left] == owners[right]) != internal):
        raise ValueError('Endpoint ownership does not match edge provenance')
    direction = edge.get('directed', False)
    if not isinstance(direction, bool) or (direction and not internal):
        raise ValueError('Invalid edge direction')
    return tuple(sorted((left, right)))


def _port_graph_physical_pairs(snapshot, owners):
    pairs = set()
    for edge in snapshot['edges']:
        provenance = edge.get('provenance')
        if provenance == 'declared_internal_passage':
            _port_graph_pair(edge, owners, True)
            continue
        if provenance != 'physical_is_connected_to':
            raise ValueError('Unknown port edge provenance')
        pair = _port_graph_pair(edge, owners, False)
        if pair in pairs:
            raise ValueError('Duplicate physical pair')
        pairs.add(pair)
    return pairs


def compose_port_graph(snapshot, internal_passages):
    owners = _port_graph_owners(snapshot)
    _port_graph_physical_pairs(snapshot, owners)
    edges, identifiers = [], set()
    for raw in snapshot['edges']:
        edge = dict(raw)
        key = edge.get('id')
        if (edge['provenance'] != 'physical_is_connected_to' or
                not isinstance(key, _port_graph_text_types) or not key or key in identifiers):
            raise ValueError('Expected uniquely identified physical snapshot edges')
        identifiers.add(key)
        edges.append(edge)
    pairs = set()
    for declaration in internal_passages:
        edge = dict(declaration)
        if edge.get('provenance') != 'declared_internal_passage':
            raise ValueError('Explicit internal passage provenance required')
        pair = _port_graph_pair(edge, owners, True)
        key = edge.get('id', 'passage|' + '|'.join(pair))
        if (not isinstance(key, _port_graph_text_types) or
                not key or key in identifiers or pair in pairs):
            raise ValueError('Invalid edge identity or duplicate passage pair')
        edge['id'] = key
        pairs.add(pair)
        identifiers.add(key)
        edges.append(edge)
    result = dict(snapshot)
    result['edges'] = edges
    return result


def compare_physical_pairs(before, after):
    left = _port_graph_physical_pairs(before, _port_graph_owners(before))
    right = _port_graph_physical_pairs(after, _port_graph_owners(after))
    return {'added': sorted(right - left), 'removed': sorted(left - right),
            'complete': bool(before.get('topology_complete') and after.get('topology_complete'))}
```

## Adaptation and limits

Preserve document namespaces when merging outputs and reacquire native ports after regeneration. A system ID records membership separately from physical edges and internal passages. An absent passage leaves reachability through the owner unknown unless the caller can establish a complete passage policy for its scope. Review the snapshot's completeness before interpreting missing pairs or reachable ports. For rectangular matching, convert feet at the signature boundary, preserve width/height order and use the captured frames to check axis correspondence. Similar sizes and proximity supply candidates for matching. Live API checks and explicit endpoint identity establish a joint.

## Verification

Offline mocks cover MEPCurve and family managers, HVAC physical filtering, reciprocal joints, 64-bit identities, local axes, profile dimensions, system IDs, external reference ports and incomplete reads. Composition cases exercise an explicit straight-duct passage, isolated circuits on one owner, invalid declarations and a branch swap with equal reachability. Native connector enumeration, membership and regenerated connection states remain pending native checks.

## Provenance

Adapted from [Revit Core at f6b4a430](https://github.com/Krankort224/Revit-automatization/blob/f6b4a4301ef70187780150acf44f6e5140a6c339/src/block_0_core/block_0_core_current.py), `connector_manager_of`, `connectors_of`, `connector_refs`, `build_system_graph_layer`; and [CFD parameter fill at 6f6ff374](https://github.com/Krankort224/CFD-modeling/blob/6f6ff37416a4145313737cb9c23a311d3e8ebedb/tools/py/20_VRU_FillParameters.py), `connector_manager`, `physical_hvac_connectors`. Added exact domain/type exclusions and verified reciprocal physical edges; removed proximity and implicit global documents.
