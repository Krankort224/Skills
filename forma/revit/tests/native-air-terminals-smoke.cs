// blocks: checked-model-edit terminal-attachment joint-check annotation-state
public static class McpDynamicScript
{
    private static readonly double LinearTolerance = Mm(0.05);
    private const double AngularTolerance = 0.0001;

    public static object Run(UIApplication app)
    {
        var active = app.ActiveUIDocument?.Document;
        var modified = active?.IsModified;
        var fixture = app.Application.NewProjectDocument(UnitSystem.Metric);
        bool close = true;
        try
        {
            Node split;
            Node standalone;
            ElementId narrow;
            ElementId wide;
            using (var transaction = Begin(fixture, "Build round duct air terminal fixtures"))
            {
                Check(fixture.LoadFamily(McpSkillFixture.TerminalFamily, out var family), "Could not load the fixture family.");
                var terminalType = family.GetFamilySymbolIds().Select(id => (FamilySymbol)fixture.GetElement(id))
                    .Single(s => s.Name == McpSkillFixture.TerminalType);
                terminalType.Activate();
                var level = new FilteredElementCollector(fixture).OfClass(typeof(Level)).Cast<Level>()
                    .OrderBy(l => l.Elevation).First();
                var ductType = new FilteredElementCollector(fixture).OfClass(typeof(DuctType)).Cast<DuctType>()
                    .First(t => t.Shape == ConnectorProfileType.Round);
                var returnType = new FilteredElementCollector(fixture).OfClass(typeof(MechanicalSystemType))
                    .Cast<MechanicalSystemType>().First(t => t.SystemClassification == MEPSystemClassification.ReturnAir);

                split = BuildNode(fixture, level, ductType, returnType, terminalType, 0, true);
                standalone = BuildNode(fixture, level, ductType, returnType, terminalType, 4000, false);
                var start = new XYZ(Mm(8000), 0, level.Elevation);
                var joint = start + XYZ.BasisZ * Mm(1200);
                narrow = CreateDuct(fixture, level, ductType, returnType, start, joint, 100).Id;
                wide = CreateDuct(fixture, level, ductType, returnType, joint, joint + XYZ.BasisZ * Mm(1200), 125).Id;
                Commit(transaction);
            }

            VerifyNode(fixture, split, false);
            VerifyNode(fixture, standalone, false);
            var dry = Edit(fixture, split, true, false);
            Check(dry.Transaction == TransactionStatus.Committed && dry.Group == TransactionStatus.RolledBack,
                "Merge dry run did not commit and roll back natively.");
            VerifyNode(fixture, split, false);

            var incompatible = PhysicalHvac.Ports(fixture.GetElement(narrow)).First(p=>p.ConnectorType==ConnectorType.End);
            var original = PortSnapshot.Capture(incompatible, "fixture");
            var width = ((Duct)fixture.GetElement(wide)).Diameter;
            var rejected = JointCheck.Compare(original,original,LinearTolerance,AngularTolerance,
                section:new[]{width}).Contains("section");
            Check(rejected && fixture.GetElement(narrow)!=null && fixture.GetElement(wide)!=null, "Diameter mismatch missed");

            var cancelledAfterCommit = false;
            try
            {
                Edit(fixture,split,false,false,() => {
                    if (!fixture.IsModifiable && fixture.GetElement(split.RemoveId) == null)
                        throw new OperationCanceledException("Smoke cancellation after the child committed.");
                });
            }
            catch (OperationCanceledException) { cancelledAfterCommit = true; }
            Check(cancelledAfterCommit, "The post-commit cancellation did not reach the rollback path.");
            VerifyNode(fixture, split, false);

            var merged = Edit(fixture, split, false, false);
            Check(merged.Transaction == TransactionStatus.Committed && merged.Group == TransactionStatus.Committed, "Merge status");
            VerifyNode(fixture, split, true);

            var originalBasisY = PhysicalHvac.AtEnd(fixture.GetElement(standalone.KeepId), standalone.Start,
                LinearTolerance).CoordinateSystem.BasisY;
            var rebuilt = Edit(fixture, standalone, false, true);
            var rotatedBasisY = PhysicalHvac.AtEnd(fixture.GetElement(standalone.KeepId), standalone.Start,
                LinearTolerance).CoordinateSystem.BasisY;
            Check(rebuilt.Group == TransactionStatus.Committed
                && Math.Abs(originalBasisY.DotProduct(rotatedBasisY)) <= Math.Sin(AngularTolerance),
                "Standalone repair did not retain the duct and apply the axial quarter-turn.");
            VerifyNode(fixture, standalone, false);

            foreach (var node in new[] { split, standalone })
            {
                ProbeEdit(fixture, node, McpSkillFixture.WidthParameter);
                ProbeEdit(fixture, node, McpSkillFixture.TapDepthParameter);
            }
            VerifyNode(fixture, split, true);
            VerifyNode(fixture, standalone, false);
            return new
            {
                ok = true,
                revitBuild = app.Application.VersionBuild,
                gatewayAssembly = typeof(RvtMcp.Plugin.SafeFailuresPreprocessor).Assembly.GetName().Version.ToString(),
                mergedTerminals = split.TerminalIds.Length,
                standaloneTerminals = standalone.TerminalIds.Length,
                dryRunRolledBack = true,
                postCommitCancellationRolledBack = true,
                mismatchedDiameterRejected = true,
                quarterTurnVerified = true,
                parameterEditsCommittedAndRolledBack = 6
            };
        }
        catch (ModelEditFailure e) when (e.RequiresHost) { close = false; throw; }
        finally
        {
            if (close)
            {
                Check(fixture.Close(false), "The disposable fixture did not close.");
                Check(Equals(app.ActiveUIDocument?.Document,active) && active?.IsModified==modified,
                    "Active project changed");
            }
        }
    }

    private sealed class Node
    {
        public readonly ElementId KeepId;
        public readonly ElementId RemoveId;
        public readonly ElementId[] Terminals;
        public readonly ElementId[] Hosts;
        public readonly ElementId[] Boundaries;
        public readonly XYZ[] Origins;
        public readonly XYZ[] Normals;
        public readonly XYZ Start;
        public readonly XYZ Joint;
        public readonly XYZ Finish;

        public Node(Duct keep, Duct remove, FamilyInstance[] terminals, Duct[] hosts, Duct[] boundaries,
            XYZ start, XYZ joint, XYZ finish)
        {
            KeepId = keep.Id;
            RemoveId = remove?.Id;
            Terminals = terminals.Select(t => t.Id).ToArray();
            Hosts = hosts.Select(h => h.Id).ToArray();
            Boundaries = boundaries.Select(b => b.Id).ToArray();
            var connectors = terminals.Select(t => PhysicalHvac.Ports(t).Single()).ToArray();
            Origins = connectors.Select(c => c.Origin).ToArray();
            Normals = connectors.Select(c => c.CoordinateSystem.BasisZ).ToArray();
            Start = start;
            Joint = joint;
            Finish = finish;
        }

        public ElementId[] TerminalIds => Terminals;
    }

    private static Node BuildNode(Document doc, Level level, DuctType ductType, MechanicalSystemType systemType,
        FamilySymbol terminalType, double x, bool split)
    {
        var start = new XYZ(Mm(x), 0, level.Elevation + Mm(600));
        var joint = start + XYZ.BasisZ * Mm(1200);
        var finish = joint + XYZ.BasisZ * Mm(1200);
        var keep = CreateDuct(doc, level, ductType, systemType, start, split ? joint : finish, 100);
        var remove = split ? CreateDuct(doc, level, ductType, systemType, joint, finish, 100) : null;
        var lower = CreateDuct(doc, level, ductType, systemType, start - XYZ.BasisZ * Mm(300), start, 100);
        var upper = CreateDuct(doc, level, ductType, systemType, finish, finish + XYZ.BasisZ * Mm(300), 100);
        doc.Regenerate();
        ConnectEnds(lower, keep, start);
        ConnectEnds(remove ?? keep, upper, finish);
        if (split)
            ConnectEnds(keep, remove, joint);

        var hosts = split ? new[] { keep, remove } : new[] { keep };
        var terminals = hosts.Select((host, index) =>
        {
            var centerline = ((LocationCurve)host.Location).Curve;
            var center = centerline.Evaluate(0.5, true);
            var outward = PhysicalHvac.AtEnd(host, centerline.GetEndPoint(0), LinearTolerance).CoordinateSystem.BasisY;
            var p = center - outward * Mm(50);
            var terminal = doc.Create.NewFamilyInstance(p, terminalType, level,
                Autodesk.Revit.DB.Structure.StructuralType.NonStructural);
            ParameterByName(terminal, McpSkillFixture.WidthParameter).Set(Mm(150));
            ParameterByName(terminal, McpSkillFixture.HeightParameter).Set(Mm(100));
            ParameterByName(terminal, McpSkillFixture.TapDepthParameter).Set(Mm(20));
            Tap(terminal).Set(0);
            terminal.get_Parameter(BuiltInParameter.ALL_MODEL_MARK).Set("Smoke-" + x + "-" + index);
            return terminal;
        }).ToArray();
        doc.Regenerate();

        var system = MechanicalSystem.Create(doc, systemType.Id, "Smoke Return " + x);
        var ports = new ConnectorSet();
        foreach (var terminal in terminals)
            ports.Insert(PhysicalHvac.Ports(terminal).Single());
        system.Add(ports);
        doc.Regenerate();
        for (var i = 0; i < terminals.Length; i++)
            Check(MechanicalUtils.ConnectAirTerminalOnDuct(doc, terminals[i].Id, hosts[i].Id), "Could not build a Curve connection.");
        foreach (var terminal in terminals)
            Tap(terminal).Set(1);
        doc.Regenerate();
        return new Node(keep, remove, terminals, hosts, new[] { lower, upper }, start, joint, finish);
    }

    // Local arrangement of calls for these fixtures only. The original node remains the rollback oracle.
    private static ModelEditReceipt Edit(Document doc, Node node, bool dryRun, bool quarterTurn, Action cancel=null)
    {
        var keep = node.KeepId;
        var split = node.RemoveId!=null;
        var line = Line.CreateBound(node.Start,node.Finish);
        FamilyInstance Terminal(int i) => (FamilyInstance)doc.GetElement(node.Terminals[i]);
        Connector End(ElementId id,XYZ pt) => PhysicalHvac.AtEnd(doc.GetElement(id),pt,LinearTolerance);
        var retained = node.Terminals.Concat(node.Boundaries).Concat(new[]{keep}).ToArray();
        var notes = retained.ToDictionary(id=>id,id=>AnnotationState.Dependents(doc.GetElement(id)));
        var terminalTypes = node.Terminals.Select(id=>doc.GetElement(id).GetTypeId()).ToArray();
        var points = node.Terminals.Select(id=>((LocationPoint)doc.GetElement(id).Location).Point).ToArray();
        var saved = node.Terminals.Select(id=>PortSnapshot.Capture(
            TerminalAttachment.End((FamilyInstance)doc.GetElement(id)),"fixture")).ToArray();
        var neighbors = node.Boundaries.SelectMany(id=>PhysicalHvac.Ports(doc.GetElement(id)))
            .Select(c=>PortSnapshot.Capture(c,"fixture")).ToArray();
        var flows = node.Terminals.Select(id=>doc.GetElement(id).get_Parameter(BuiltInParameter.RBS_DUCT_FLOW_PARAM)?.AsDouble()).ToArray();
        void Verify(bool original)
        {
            VerifyNode(doc,node,!original && split);
            foreach (var id in retained)
                Check(notes[id].Differences(AnnotationState.Dependents(doc.GetElement(id)),LinearTolerance).Length==0,"Annotation changed");
            foreach (var prior in neighbors) {
                var current = PhysicalHvac.Resolve(doc,new ElementId(prior.OwnerId),prior.ConnectorId);
                var changed = !original && split && prior.OwnerId==node.Boundaries[1].IntegerValue && prior.Peers.Length==1;
                var links = changed ? new[]{PortSnapshot.PortKey(End(keep,node.Finish),"fixture")} : prior.Peers;
                var diff = JointCheck.Compare(prior,PortSnapshot.Capture(current,"fixture"),LinearTolerance,AngularTolerance,peers:links);
                Check(diff.Length==0,"Boundary " + string.Join(",",diff));
            }
            for (int i=0;i<saved.Length;i++) {
                var terminal=Terminal(i);
                Check(terminal.GetTypeId()==terminalTypes[i] &&
                    ((LocationPoint)terminal.Location).Point.DistanceTo(points[i])<=LinearTolerance,
                    "Terminal type or insertion point changed");
                var expected=(Duct)doc.GetElement(original ? node.Hosts[i] : keep);
                var peer=TerminalAttachment.HostPort(terminal,expected);
                var diff=JointCheck.Compare(saved[i],PortSnapshot.Capture(TerminalAttachment.End(terminal),"fixture"),
                    LinearTolerance,AngularTolerance,peers:new[]{PortSnapshot.PortKey(peer,"fixture")});
                Check(diff.Length==0 && flows[i]==terminal.get_Parameter(BuiltInParameter.RBS_DUCT_FLOW_PARAM)?.AsDouble(),
                    "Terminal changed " + string.Join(",",diff));
            }
        }
        return CheckedModelEdit.Run(doc,"Fixture attachment",dryRun,()=>{
            for(int i=0;i<saved.Length;i++) {
                var t=Terminal(i);
                TerminalAttachment.End(t).DisconnectFrom(TerminalAttachment.HostPort(t,(Duct)doc.GetElement(node.Hosts[i])));
                Tap(t).Set(0);
            }
            doc.Regenerate();
            End(node.Boundaries[0],node.Start).DisconnectFrom(End(keep,node.Start));
            End(node.Boundaries[1],node.Finish).DisconnectFrom(End(node.RemoveId??keep,node.Finish));
            if (split) {
                End(keep,node.Joint).DisconnectFrom(End(node.RemoveId,node.Joint));
                var allowed=doc.GetElement(node.RemoveId).GetDependentElements(
                    new ElementCategoryFilter(BuiltInCategory.OST_DuctCurvesCenterLine));
                var deleted=doc.Delete(node.RemoveId);
                Check(deleted.Contains(node.RemoveId) && deleted.All(i=>i==node.RemoveId||allowed.Contains(i)), "Unplanned removal");
                ((LocationCurve)doc.GetElement(keep).Location).Curve=line;
                doc.Regenerate();
            }
            if (quarterTurn) {
                ElementTransformUtils.RotateElement(doc,keep,line,Math.PI/2);
                doc.Regenerate();
            }
            End(keep,node.Start).ConnectTo(End(node.Boundaries[0],node.Start));
            End(keep,node.Finish).ConnectTo(End(node.Boundaries[1],node.Finish));
            doc.Regenerate();
            for(int i=0;i<saved.Length;i++) TerminalAttachment.Attach(Terminal(i),(Duct)doc.GetElement(keep));
            for(int i=0;i<saved.Length;i++) Tap(Terminal(i)).Set(1);
            doc.Regenerate();
        },()=>Verify(false),()=>Verify(true),cancel);
    }

    private static void VerifyNode(Document doc, Node node, bool merged)
    {
        var keep = (Duct)doc.GetElement(node.KeepId);
        var remove = node.RemoveId == null ? null : doc.GetElement(node.RemoveId) as Duct;
        Check(keep != null && (remove == null) == (merged || node.RemoveId == null), "A duct has the wrong identity.");
        var expectedEnd = remove == null ? node.Finish : node.Joint;
        var line = ((LocationCurve)keep.Location).Curve;
        Check(line.GetEndPoint(0).DistanceTo(node.Start) <= LinearTolerance
            && line.GetEndPoint(1).DistanceTo(expectedEnd) <= LinearTolerance
            && Math.Abs(keep.Diameter - Mm(100)) <= LinearTolerance, "The retained duct changed section or endpoints.");
        VerifyEnd(keep, node.Start, node.Boundaries[0]);
        VerifyEnd(remove ?? keep, node.Finish, node.Boundaries[1]);
        if (remove != null)
            VerifyEnd(keep, node.Joint, node.RemoveId);
        for (var i = 0; i < node.TerminalIds.Length; i++)
        {
            VerifyTerminal(doc, node, i, merged ? node.KeepId : node.Hosts[i]);
            var terminal = (FamilyInstance)doc.GetElement(node.TerminalIds[i]);
            Check(Tap(terminal).AsInteger() == 1
                && Math.Abs(ParameterByName(terminal, McpSkillFixture.WidthParameter).AsDouble() - Mm(150)) < LinearTolerance
                && Math.Abs(ParameterByName(terminal, McpSkillFixture.TapDepthParameter).AsDouble() - Mm(20)) < LinearTolerance
                && terminal.get_Parameter(BuiltInParameter.ALL_MODEL_MARK).AsString().StartsWith("Smoke-", StringComparison.Ordinal),
                "The tap, original parameter values or terminal mark were lost.");
        }
    }

    private static void ProbeEdit(Document doc, Node node, string name)
    {
        using (var group = new TransactionGroup(doc, "Probe air terminal editability"))
        {
            Check(group.Start() == TransactionStatus.Started, "Could not start the edit probe.");
            using (var transaction = Begin(doc, "Change terminal instance parameter"))
            {
                foreach (var id in node.TerminalIds)
                {
                    var parameter = ParameterByName((FamilyInstance)doc.GetElement(id), name);
                    Check(parameter.Set(parameter.AsDouble() + Mm(1)), "The fixture parameter did not change.");
                }
                Commit(transaction);
            }
            for (var i = 0; i < node.TerminalIds.Length; i++)
                VerifyTerminal(doc, node, i, node.KeepId);
            Check(group.RollBack() == TransactionStatus.RolledBack, "The probe values did not roll back.");
        }
    }

    private static void VerifyTerminal(Document doc, Node node, int index, ElementId ductId)
    {
        var terminal = (FamilyInstance)doc.GetElement(node.TerminalIds[index]);
        var owner = (Duct)doc.GetElement(ductId);
        var end = PhysicalHvac.Ports(terminal).Single();
        var peer = PhysicalHvac.Peers(end).Single();
        Check(peer.Owner.Id == ductId && peer.ConnectorType == ConnectorType.Curve
            && end.MEPSystem?.Id == owner.MEPSystem?.Id && end.MEPSystem != null
            && end.Origin.DistanceTo(node.Origins[index]) <= LinearTolerance
            && end.CoordinateSystem.BasisZ.DotProduct(node.Normals[index]) >= Math.Cos(AngularTolerance),
            "A terminal lost its duct, system, insertion point or direction.");
    }

    private static void VerifyEnd(Duct duct, XYZ point, ElementId peer)
    {
        var end = PhysicalHvac.AtEnd(duct, point, LinearTolerance);
        Check(PhysicalHvac.Peers(end).Single().Owner.Id == peer, "An exterior duct connection changed.");
    }

    private static Duct CreateDuct(Document doc, Level level, DuctType type, MechanicalSystemType system, XYZ a, XYZ b, double mm)
    {
        var duct = Duct.Create(doc, system.Id, type.Id, level.Id, a, b);
        duct.get_Parameter(BuiltInParameter.RBS_CURVE_DIAMETER_PARAM).Set(Mm(mm));
        return duct;
    }

    private static void ConnectEnds(Duct a, Duct b, XYZ p) =>
        PhysicalHvac.AtEnd(a, p, LinearTolerance).ConnectTo(PhysicalHvac.AtEnd(b, p, LinearTolerance));

    private static Parameter Tap(FamilyInstance terminal) => ParameterByName(terminal, McpSkillFixture.TapParameter);
    private static Parameter ParameterByName(FamilyInstance terminal, string name) => terminal.GetParameters(name).Single();
    private static double Mm(double value) => UnitUtils.ConvertToInternalUnits(value, UnitTypeId.Millimeters);

    private static Transaction Begin(Document doc, string name)
    {
        var transaction = new Transaction(doc, name);
        Check(transaction.Start() == TransactionStatus.Started, "Could not start " + name + ".");
        transaction.SetFailureHandlingOptions(transaction.GetFailureHandlingOptions()
            .SetFailuresPreprocessor(new RejectFailures()).SetClearAfterRollback(true));
        return transaction;
    }

    private static void Commit(Transaction transaction)
    {
        var options = transaction.GetFailureHandlingOptions();
        var observed = (RejectFailures)options.GetFailuresPreprocessor();
        Check(transaction.Commit() == TransactionStatus.Committed,
            transaction.GetName() + " failed: " + string.Join(" | ", observed.Messages));
    }

    private sealed class RejectFailures : IFailuresPreprocessor
    {
        public readonly List<string> Messages = new List<string>();

        public FailureProcessingResult PreprocessFailures(FailuresAccessor accessor)
        {
            var failures = accessor.GetFailureMessages();
            Messages.AddRange(failures.Select(f => f.GetSeverity() + ": " + f.GetDescriptionText()));
            return failures.Count == 0 ? FailureProcessingResult.Continue : FailureProcessingResult.ProceedWithRollBack;
        }
    }

    private static void Check(bool condition, string reason)
    {
        if (!condition)
            throw new InvalidOperationException(reason);
    }
}
