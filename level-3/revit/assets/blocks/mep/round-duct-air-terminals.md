# Direct air terminals on a round duct

## Contract

| Field | Value |
| --- | --- |
| id | round-duct-air-terminals |
| group | mep |
| status | reviewed |
| language | csharp |
| runtime | Revit 2022.1 / rvt-mcp / C# |
| verification | runtime |
| dependencies | physical-hvac, checked-model-edit |
| mutation | document-write |

## Purpose

Rebuilds direct air terminal connections on a straight round duct. Optionally merges a second round duct joined end to end, preserving the retained duct and the existing air terminal instances. Supports a single terminal on a standalone riser.

## Inputs and outputs

Supply a writable project document outside an open transaction, the retained duct ID, and the second duct ID for a merge. Pass `null` for the second duct to work on a standalone duct. Both ducts must have the same type, diameter, system type, workset, phase and design option. Supply a positive linear tolerance in Revit internal units and an angular tolerance in radians below π/2.

`quarterTurn` requests a 90° rotation about the final duct centerline. Use it when a bounded test shows that this repair preserves the outlets' positions and makes their parameters editable. `tapParameter`, when supplied, resolves a writable instance Yes/No parameter for each terminal. Resolve its identity from the project binding. A separate callback supplies cancellation.

The receipt contains the native transaction and group statuses, affected terminal IDs, retained duct ID and optional removed duct ID. Preview the same operation with `dryRun`, which commits the native child transaction and rolls the group back. Rejections identify the violated invariant or native transaction status. Inspect recorded Revit failures for the severity and failing element IDs.

## Implementation

```csharp
public sealed class RoundDuctAirTerminalEditReceipt
{
    public readonly ModelEditReceipt Edit;
    public readonly ElementId RetainedDuctId;
    public readonly ElementId RemovedDuctId;
    public readonly ElementId[] TerminalIds;

    public RoundDuctAirTerminalEditReceipt(
        ModelEditReceipt edit, ElementId retainedDuctId, ElementId removedDuctId, ElementId[] terminalIds)
    {
        Edit = edit;
        RetainedDuctId = retainedDuctId;
        RemovedDuctId = removedDuctId;
        TerminalIds = terminalIds;
    }
}

public static class RoundDuctAirTerminals
{
    public static RoundDuctAirTerminalEditReceipt Run(
        Document doc, ElementId keepId, ElementId removeId,
        double linearTolerance, double angularTolerance, bool dryRun,
        bool quarterTurn = false, Func<FamilyInstance, Parameter> tapParameter = null,
        Action checkCancellation = null)
    {
        Require(doc != null && !doc.IsFamilyDocument && !doc.IsReadOnly && !doc.IsModifiable,
            "A writable project document outside a transaction is required.");
        Require(linearTolerance > 0 && !double.IsInfinity(linearTolerance)
            && angularTolerance > 0 && angularTolerance < Math.PI / 2, "Invalid tolerances.");
        checkCancellation?.Invoke();

        var keep = new Span(doc, keepId, linearTolerance);
        var remove = removeId == null ? null : new Span(doc, removeId, linearTolerance);
        var ends = keep.Ends;
        var spans = remove == null ? new[] { keep } : new[] { keep, remove };
        var cosine = Math.Cos(angularTolerance);
        if (remove != null)
        {
            Require(keep.Duct.Id != remove.Duct.Id
                && keep.Duct.GetTypeId() == remove.Duct.GetTypeId(), "Expected two distinct ducts of the same type.");
            Require(Math.Abs(keep.Diameter - remove.Diameter) <= linearTolerance, "Round diameters differ.");
            Require(keep.Duct.WorksetId == remove.Duct.WorksetId
                && (keep.Duct.DesignOption?.Id ?? ElementId.InvalidElementId)
                    == (remove.Duct.DesignOption?.Id ?? ElementId.InvalidElementId)
                && keep.Duct.CreatedPhaseId == remove.Duct.CreatedPhaseId
                && keep.Duct.DemolishedPhaseId == remove.Duct.DemolishedPhaseId,
                "The spans have different worksets, phases or design options.");
            Require(keep.SystemId == remove.SystemId && keep.SystemTypeId == remove.SystemTypeId,
                "The spans belong to different duct systems.");
            Require(SameOrEmpty(keep.Duct, remove.Duct, BuiltInParameter.ALL_MODEL_MARK)
                && SameOrEmpty(keep.Duct, remove.Duct, BuiltInParameter.ALL_MODEL_INSTANCE_COMMENTS),
                "The removable span carries a conflicting mark or comment.");
            var keepSeam = keep.Ends.SingleOrDefault(e => e.Peer?.OwnerId == removeId);
            var removeSeam = remove.Ends.SingleOrDefault(e => e.Peer?.OwnerId == keepId);
            Require(keepSeam != null && removeSeam != null
                && keepSeam.Peer.PortId == removeSeam.Port.PortId
                && removeSeam.Peer.PortId == keepSeam.Port.PortId
                && Near(keepSeam.Port.Origin, removeSeam.Port.Origin, linearTolerance)
                && keepSeam.Port.Normal.DotProduct(removeSeam.Port.Normal) <= -cosine,
                "The spans need one coincident, directly connected End-to-End joint.");
            var far = remove.Ends.Single(e => e != removeSeam);
            ends = keepSeam == keep.Ends[0]
                ? new[] { far, keep.Ends[1] }
                : new[] { keep.Ends[0], far };
            var combined = Line.CreateBound(ends[0].Port.Origin, ends[1].Port.Origin);
            Require(Math.Abs(combined.Length - keep.Length - remove.Length) <= linearTolerance
                && combined.Distance(keepSeam.Port.Origin) <= linearTolerance
                && combined.Distance(removeSeam.Port.Origin) <= linearTolerance,
                "The joint is not on one continuous centerline.");
        }

        var terminals = spans.SelectMany(span => ReadTerminals(span, tapParameter)).ToArray();
        Require(terminals.Length > 0 && terminals.Select(t => t.Id).Distinct().Count() == terminals.Length,
            "Expected distinct terminals directly connected through Curve ports.");
        Require(terminals.All(t => t.Port.SystemId == keep.SystemId),
            "Terminal systems differ from the retained duct system.");

        var rewireEnds = remove != null || quarterTurn;
        var neighbors = ends.Where(e => e.Peer != null).Select(e => e.Peer.OwnerId).Distinct()
            .SelectMany(id => PhysicalHvac.Ports(doc.GetElement(id)).Select(c => new PortState(c))).ToArray();
        if (rewireEnds)
            foreach (var ownerId in neighbors.Select(p => p.OwnerId).Distinct())
                RequireEditable(doc.GetElement(ownerId));

        var allowedDeletes = new HashSet<ElementId>();
        if (remove != null)
        {
            allowedDeletes.Add(removeId);
            foreach (var dependent in Dependents(remove.Duct))
            {
                Require(dependent.Category?.Id.IntegerValue == (int)BuiltInCategory.OST_DuctCurvesCenterLine,
                    "The removable span has a protected dependent: " + dependent.Id.IntegerValue + ".");
                allowedDeletes.Add(dependent.Id);
            }
        }
        var permittedNativeDeletes = new HashSet<ElementId>(allowedDeletes);
        permittedNativeDeletes.UnionWith(terminals.SelectMany(t => CutFittings(doc.GetElement(t.Id)))
            .Select(f => f.Id));
        var committedDeletes = new HashSet<ElementId>();
        const string label = "Reconnect air terminals on round duct";
        void ObserveCommit(object sender, Autodesk.Revit.DB.Events.DocumentChangedEventArgs args)
        {
            if (args.Operation == Autodesk.Revit.DB.Events.UndoOperation.TransactionCommitted
                && args.GetDocument().Equals(doc) && args.GetTransactionNames().Contains(label))
                committedDeletes.UnionWith(args.GetDeletedElementIds());
        }

        var finalAxis = Line.CreateBound(ends[0].Port.Origin, ends[1].Port.Origin);
        var referenceEnd = ends.First(e => e.Port.OwnerId == keepId);
        var transverse = PhysicalHvac.Resolve(doc, keepId, referenceEnd.Port.PortId).CoordinateSystem.BasisY;
        var expectedRoll = quarterTurn ? Transform.CreateRotation(finalAxis.Direction, Math.PI / 2).OfVector(transverse) : transverse;

        void Mutate()
        {
            foreach (var terminal in terminals)
            {
                checkCancellation?.Invoke();
                var port = terminal.Port.Resolve(doc);
                port.DisconnectFrom(PhysicalHvac.Peers(port).Single());
                if (terminal.TapEnabled == 1)
                    terminal.SetTap(doc, tapParameter, 0);
            }
            doc.Regenerate();

            if (rewireEnds)
                foreach (var end in ends.Where(e => e.Peer != null))
                    end.Port.Resolve(doc).DisconnectFrom(end.Peer.Resolve(doc));

            if (remove != null)
            {
                var removedPort = remove.Ends.Single(e => e.Peer?.OwnerId == keepId);
                removedPort.Port.Resolve(doc).DisconnectFrom(removedPort.Peer.Resolve(doc));
                var deleted = doc.Delete(removeId);
                Require(deleted.Contains(removeId) && deleted.All(allowedDeletes.Contains),
                    "Deleting the span would also delete an element outside the planned scope.");
                ((LocationCurve)doc.GetElement(keepId).Location).Curve = finalAxis;
                doc.Regenerate();
            }

            if (quarterTurn)
            {
                ElementTransformUtils.RotateElement(doc, keepId, finalAxis, Math.PI / 2);
                doc.Regenerate();
            }
            if (rewireEnds)
            {
                foreach (var end in ends.Where(e => e.Peer != null))
                    PhysicalHvac.AtEnd(doc.GetElement(keepId), end.Port.Origin, linearTolerance).ConnectTo(end.Peer.Resolve(doc));
                doc.Regenerate();
            }

            foreach (var terminal in terminals)
            {
                checkCancellation?.Invoke();
                Require(MechanicalUtils.ConnectAirTerminalOnDuct(doc, terminal.Id, keepId),
                    "Cannot reconnect terminal " + terminal.Id.IntegerValue + ".");
            }
            // Restore the family geometry after all native side connections exist.
            foreach (var terminal in terminals.Where(t => t.TapEnabled == 1))
                terminal.SetTap(doc, tapParameter, 1);
            doc.Regenerate();
        }

        void Verify(bool restored)
        {
            if (!restored)
            {
                Require(committedDeletes.All(permittedNativeDeletes.Contains),
                    "The native transaction deleted an element outside the planned scope.");
                if (remove != null)
                    Require(doc.GetElement(removeId) == null, "The removable span still exists.");
            }
            foreach (var span in restored ? spans : new[] { keep })
            {
                var expected = restored ? span.Ends : ends;
                var duct = doc.GetElement(span.Id) as Duct;
                Require(duct != null && duct.GetTypeId() == span.TypeId && SystemId(duct) == span.SystemId
                    && DuctSystemType(duct) == span.SystemTypeId,
                    "Duct type or system changed.");
                span.Annotations.Verify(duct, linearTolerance);
                var line = (duct.Location as LocationCurve)?.Curve as Line;
                Require(line != null && Near(line.GetEndPoint(0), expected[0].Port.Origin, linearTolerance)
                    && Near(line.GetEndPoint(1), expected[1].Port.Origin, linearTolerance), "Duct endpoints changed.");
                foreach (var end in expected)
                {
                    var port = PhysicalHvac.AtEnd(duct, end.Port.Origin, linearTolerance);
                    end.Port.Verify(port, linearTolerance, cosine);
                    if (end.Peer == null)
                        Require(PhysicalHvac.Peers(port).Length == 0, "An existing open end was connected.");
                    else
                        Require(PhysicalHvac.Peers(port).Length == 1 && port.IsConnectedTo(end.Peer.Resolve(doc)),
                            "An end connection changed.");
                }
                var sideCount = PhysicalHvac.Ports(duct).Count(p => p.ConnectorType == ConnectorType.Curve);
                Require(sideCount == terminals.Count(t => !restored || t.HostId == span.Id),
                    "The number of side connections changed.");
            }
            foreach (var neighbor in neighbors)
            {
                var port = neighbor.Resolve(doc);
                neighbor.Verify(port, linearTolerance, cosine);
                var boundary = ends.SingleOrDefault(e => e.Peer != null && e.Peer.Matches(port));
                if (restored || boundary == null)
                    Require(neighbor.Links.SequenceEqual(LinkKeys(port)), "A neighboring connection changed.");
                else
                    Require(PhysicalHvac.Peers(port).Length == 1, "An external joint has an extra connection.");
            }
            if (!restored && quarterTurn)
            {
                var basisY = PhysicalHvac.AtEnd(doc.GetElement(keepId), referenceEnd.Port.Origin, linearTolerance).CoordinateSystem.BasisY;
                Require(basisY.DotProduct(expectedRoll) >= cosine, "The requested axial rotation did not persist.");
            }
            foreach (var terminal in terminals)
                terminal.Verify(doc, restored ? terminal.HostId : keepId, tapParameter, linearTolerance, cosine);
        }

        var application = doc.Application;
        application.DocumentChanged += ObserveCommit;
        try
        {
            var edit = CheckedModelEdit.Run(doc, label, dryRun, Mutate, () => Verify(false),
                () => Verify(true), checkCancellation);
            return new RoundDuctAirTerminalEditReceipt(edit, keepId, removeId, terminals.Select(t => t.Id).ToArray());
        }
        finally
        {
            application.DocumentChanged -= ObserveCommit;
        }
    }

    private sealed class Span
    {
        public readonly Duct Duct;
        public readonly ElementId Id;
        public readonly ElementId TypeId;
        public readonly ElementId SystemId;
        public readonly ElementId SystemTypeId;
        public readonly double Diameter;
        public readonly double Length;
        public readonly EndState[] Ends;
        public readonly Annotations Annotations;

        public Span(Document doc, ElementId id, double tolerance)
        {
            Duct = doc.GetElement(id) as Duct;
            var line = (Duct?.Location as LocationCurve)?.Curve as Line;
            Require(line != null, "Expected a straight duct: " + id.IntegerValue + ".");
            RequireEditable(Duct);
            Require(InsulationLiningBase.GetInsulationIds(doc, id).Count == 0
                && InsulationLiningBase.GetLiningIds(doc, id).Count == 0,
                "Insulated or lined ducts require a separate coverage plan.");
            Ends = new[] { new EndState(Duct, line.GetEndPoint(0), tolerance), new EndState(Duct, line.GetEndPoint(1), tolerance) };
            Require(Ends.All(e => e.Port.Shape == ConnectorProfileType.Round)
                && Math.Abs(Ends[0].Port.Size[0] - Ends[1].Port.Size[0]) <= tolerance, "Expected a constant round section.");
            Require(PhysicalHvac.Ports(Duct).All(c => c.ConnectorType == ConnectorType.End || c.ConnectorType == ConnectorType.Curve),
                "Unsupported physical duct connector.");
            Id = id;
            TypeId = Duct.GetTypeId();
            SystemId = RoundDuctAirTerminals.SystemId(Duct);
            SystemTypeId = DuctSystemType(Duct);
            Diameter = Ends[0].Port.Size[0];
            Length = line.Length;
            Annotations = new Annotations(Duct);
        }
    }

    private sealed class EndState
    {
        public readonly PortState Port;
        public readonly PortState Peer;

        public EndState(Duct duct, XYZ point, double tolerance)
        {
            var end = PhysicalHvac.AtEnd(duct, point, tolerance);
            var peers = PhysicalHvac.Peers(end);
            Require(peers.Length <= 1 && peers.All(p => p.ConnectorType == ConnectorType.End && p.Shape == ConnectorProfileType.Round),
                "An end has an ambiguous or unsupported physical connection.");
            Port = new PortState(end);
            Peer = peers.Length == 1 ? new PortState(peers[0]) : null;
        }
    }

    private sealed class PortState
    {
        public readonly ElementId OwnerId;
        public readonly int PortId;
        public readonly ConnectorType Kind;
        public readonly ConnectorProfileType Shape;
        public readonly XYZ Origin;
        public readonly XYZ Normal;
        public readonly double[] Size;
        public readonly ElementId SystemId;
        public readonly Tuple<int, int>[] Links;

        public PortState(Connector port)
        {
            OwnerId = port.Owner.Id;
            PortId = port.Id;
            Kind = port.ConnectorType;
            Shape = port.Shape;
            Origin = port.Origin;
            Normal = port.CoordinateSystem.BasisZ;
            Size = Section(port);
            SystemId = port.MEPSystem?.Id ?? ElementId.InvalidElementId;
            Links = LinkKeys(port);
        }

        public Connector Resolve(Document doc) => PhysicalHvac.Resolve(doc, OwnerId, PortId);
        public bool Matches(Connector port) => port.Owner.Id == OwnerId && port.Id == PortId;

        public void Verify(Connector port, double tolerance, double cosine)
        {
            Require(port.ConnectorType == Kind && port.Shape == Shape && Near(port.Origin, Origin, tolerance)
                && port.CoordinateSystem.BasisZ.DotProduct(Normal) >= cosine
                && (port.MEPSystem?.Id ?? ElementId.InvalidElementId) == SystemId
                && Section(port).Zip(Size, (a, b) => Math.Abs(a - b) <= tolerance).All(ok => ok),
                "Connector geometry or system changed on " + port.Owner.Id.IntegerValue + ".");
        }
    }

    private sealed class TerminalState
    {
        public readonly ElementId Id;
        public readonly ElementId HostId;
        public readonly PortState Port;
        public readonly int? TapEnabled;
        private readonly ElementId tapId;
        private readonly ElementId typeId;
        private readonly ElementId levelId;
        private readonly XYZ point;
        private readonly XYZ widthAxis;
        private readonly XYZ heightAxis;
        private readonly string mark;
        private readonly double? flow;
        private readonly Annotations annotations;
        private readonly Tuple<ElementId, XYZ>[] cuts;

        public TerminalState(Duct host, Connector port, Func<FamilyInstance, Parameter> tapParameter)
        {
            var instance = port.Owner as FamilyInstance;
            Require(instance != null && instance.Category?.Id.IntegerValue == (int)BuiltInCategory.OST_DuctTerminal
                && instance.Host == null && instance.HostFace == null
                && instance.Location is LocationPoint && PhysicalHvac.Ports(instance).Length == 1
                && port.ConnectorType == ConnectorType.End && port.Shape == ConnectorProfileType.Rectangular,
                "Expected an unhosted air terminal with one rectangular End connector.");
            RequireEditable(instance);
            Id = instance.Id;
            HostId = host.Id;
            Port = new PortState(port);
            typeId = instance.GetTypeId();
            levelId = instance.LevelId;
            point = ((LocationPoint)instance.Location).Point;
            widthAxis = port.CoordinateSystem.BasisX;
            heightAxis = port.CoordinateSystem.BasisY;
            mark = instance.get_Parameter(BuiltInParameter.ALL_MODEL_MARK)?.AsString();
            flow = Flow(instance);
            annotations = new Annotations(instance);
            cuts = Cuts(instance).ToArray();
            if (tapParameter != null)
            {
                var parameter = tapParameter(instance);
                Require(parameter != null && parameter.Element.Id == Id && !parameter.IsReadOnly
                    && parameter.StorageType == StorageType.Integer
                    && parameter.Definition.GetDataType() == SpecTypeId.Boolean.YesNo, "Invalid instance tap parameter.");
                tapId = parameter.Id;
                TapEnabled = parameter.AsInteger();
                Require(TapEnabled == 0 || TapEnabled == 1, "Invalid tap parameter value.");
            }
        }

        public void SetTap(Document doc, Func<FamilyInstance, Parameter> tapParameter, int value)
        {
            var parameter = tapParameter((FamilyInstance)doc.GetElement(Id));
            Require(parameter?.Id == tapId && parameter.Element.Id == Id && !parameter.IsReadOnly,
                "The instance tap binding changed.");
            if (parameter.AsInteger() != value)
                Require(parameter.Set(value), "Revit rejected the instance tap parameter value.");
        }

        public void Verify(Document doc, ElementId hostId, Func<FamilyInstance, Parameter> tapParameter,
            double tolerance, double cosine)
        {
            var terminal = doc.GetElement(Id) as FamilyInstance;
            Require(terminal != null && terminal.GetTypeId() == typeId && terminal.LevelId == levelId
                && terminal.Location is LocationPoint location && Near(location.Point, point, tolerance)
                && terminal.get_Parameter(BuiltInParameter.ALL_MODEL_MARK)?.AsString() == mark
                && Flow(terminal) == flow, "Terminal identity, location, mark or flow changed: " + Id.IntegerValue + ".");
            var end = PhysicalHvac.Ports(terminal).Single();
            Port.Verify(end, tolerance, cosine);
            Require(end.CoordinateSystem.BasisX.DotProduct(widthAxis) >= cosine
                && end.CoordinateSystem.BasisY.DotProduct(heightAxis) >= cosine,
                "Terminal orientation changed: " + Id.IntegerValue + ".");
            var peers = PhysicalHvac.Peers(end);
            Require(peers.Length == 1 && peers[0].Owner.Id == hostId && peers[0].ConnectorType == ConnectorType.Curve,
                "The terminal does not have its required Curve connection: " + Id.IntegerValue + ".");
            if (TapEnabled.HasValue)
            {
                var parameter = tapParameter(terminal);
                Require(parameter?.Id == tapId && parameter.AsInteger() == TapEnabled, "Tap parameter changed.");
            }
            annotations.Verify(terminal, tolerance);
            var remaining = Cuts(terminal).ToList();
            foreach (var cut in cuts)
            {
                var index = remaining.FindIndex(c => c.Item1 == cut.Item1 && Near(c.Item2, cut.Item2, tolerance));
                Require(index >= 0, "A dependent duct fitting changed.");
                remaining.RemoveAt(index);
            }
            Require(remaining.Count == 0, "An unexpected dependent duct fitting was created.");
        }
    }

    private sealed class Annotations
    {
        private readonly ElementId[] ids;
        private readonly Dictionary<ElementId, XYZ> heads;
        private readonly Dictionary<ElementId, string[]> references;

        public Annotations(Element owner)
        {
            var dependents = Dependents(owner).Where(e => e is IndependentTag || e is Dimension).ToArray();
            ids = dependents.Select(e => e.Id).OrderBy(i => i.IntegerValue).ToArray();
            heads = dependents.OfType<IndependentTag>().ToDictionary(t => t.Id, t => t.TagHeadPosition);
            references = dependents.OfType<Dimension>().ToDictionary(d => d.Id, d => StableReferences(d));
        }

        public void Verify(Element owner, double tolerance)
        {
            var now = new Annotations(owner);
            Require(ids.SequenceEqual(now.ids)
                && heads.All(h => Near(h.Value, now.heads[h.Key], tolerance))
                && references.All(r => r.Value.SequenceEqual(now.references[r.Key])),
                "A dependent tag or dimension changed on " + owner.Id.IntegerValue + ".");
        }

        private static string[] StableReferences(Dimension dimension) =>
            dimension.References.Cast<Reference>().Select(r => r.ConvertToStableRepresentation(dimension.Document)).ToArray();
    }

    private static IEnumerable<TerminalState> ReadTerminals(Span span, Func<FamilyInstance, Parameter> tapParameter)
    {
        foreach (var curve in PhysicalHvac.Ports(span.Duct).Where(p => p.ConnectorType == ConnectorType.Curve))
        {
            var peers = PhysicalHvac.Peers(curve);
            Require(peers.Length == 1, "Expected one terminal per Curve connector.");
            yield return new TerminalState(span.Duct, peers[0], tapParameter);
        }
    }

    private static Element[] Dependents(Element e) =>
        e.GetDependentElements(null).Where(id => id != e.Id).Select(id => e.Document.GetElement(id)).Where(d => d != null).ToArray();
    private static IEnumerable<FamilyInstance> CutFittings(Element e) =>
        Dependents(e).OfType<FamilyInstance>().Where(d => d.Category?.Id.IntegerValue == (int)BuiltInCategory.OST_DuctFitting);
    private static IEnumerable<Tuple<ElementId, XYZ>> Cuts(FamilyInstance f) =>
        CutFittings(f).Select(d => Tuple.Create(d.GetTypeId(), d.GetTransform().Origin));
    private static ElementId SystemId(Duct duct) => duct.MEPSystem?.Id ?? ElementId.InvalidElementId;
    private static ElementId DuctSystemType(Duct duct) => duct.get_Parameter(BuiltInParameter.RBS_DUCT_SYSTEM_TYPE_PARAM).AsElementId();
    private static double? Flow(FamilyInstance terminal) => terminal.get_Parameter(BuiltInParameter.RBS_DUCT_FLOW_PARAM)?.AsDouble();
    private static Tuple<int, int>[] LinkKeys(Connector port) => PhysicalHvac.Peers(port)
        .Select(p => Tuple.Create(p.Owner.Id.IntegerValue, p.Id)).ToArray();

    private static double[] Section(Connector port)
    {
        if (port.Shape == ConnectorProfileType.Round)
            return new[] { 2 * port.Radius };
        if (port.Shape == ConnectorProfileType.Rectangular || port.Shape == ConnectorProfileType.Oval)
            return new[] { port.Width, port.Height };
        throw new InvalidOperationException("Unsupported connector profile on " + port.Owner.Id.IntegerValue + ".");
    }

    private static bool SameOrEmpty(Duct keep, Duct remove, BuiltInParameter name)
    {
        var value = remove.get_Parameter(name)?.AsString();
        return string.IsNullOrEmpty(value) || value == keep.get_Parameter(name)?.AsString();
    }

    private static void RequireEditable(Element element)
    {
        Require(!element.Pinned && element.GroupId == ElementId.InvalidElementId
            && (!element.Document.IsWorkshared || WorksharingUtils.GetCheckoutStatus(element.Document, element.Id) != CheckoutStatus.OwnedByOtherUser),
            "Element is pinned, grouped or checked out by another user: " + element.Id.IntegerValue + ".");
    }

    private static bool Near(XYZ first, XYZ second, double tolerance) => first.DistanceTo(second) <= tolerance;

    private static void Require(bool condition, string reason)
    {
        if (!condition)
            throw new InvalidOperationException(reason);
    }
}
```

## Adaptation and limits

Use explicit source IDs. Broad discovery, batching, parameter resolution and saving remain caller operations. Keep the retained duct with the authoritative project metadata, and check project-specific fields on a removable span before passing its ID. The removable duct can have a native centerline dependent. Insulation, lining, extra dependents and other side fittings need their own handling.

Use the [geometry and connection checks](../../../references/geometry-and-connectors.md#direct-air-terminals-on-round-ducts) after commit. Test an actual instance edit in a rollback group when persistent editability is the goal. A preserved connector pair and an accepted geometry change are separate checks. The gateway's native failure receipt records messages from its transaction preprocessor.

## Verification

The [native fixture evidence](../../../evidence/revit-2022-mcp-air-terminals.json) covers a vertical two-span merge and a standalone vertical duct with one terminal, including an axial quarter-turn and subsequent width and cut-depth edits. The fixture has no tags or spot elevations. Use a representative rollback probe for project annotation and fitting families.

## Provenance

Derived from Revit 2022.1 field repairs of split ducts and standalone round risers, including a batch failure on seven risers with one terminal each. The separately recorded fixture verifies this block's C# source.
