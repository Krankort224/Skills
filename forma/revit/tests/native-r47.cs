// blocks: checked-model-edit fitting-check takeoff-geometry annotation-state
public static class McpDynamicScript
{
    public static object Run(UIApplication app)
    {
        var active = app.ActiveUIDocument?.Document;
        var original = active?.IsModified;
        var doc = app.Application.NewProjectDocument(McpSkillFixture.DuctTemplate);
        if (doc == null || doc.Equals(active)) throw new InvalidOperationException("Expected a disposable project.");
        object result;
        bool close = true;
        try { result = Exercise(doc); }
        catch (ModelEditFailure e) when (e.RequiresHost) { close = false; throw; }
        finally { if (close) Need(doc.Close(false), "Fixture close failed"); }
        Need(Equals(app.ActiveUIDocument?.Document, active) && active?.IsModified == original, "Active project changed");
        return new { ok=true, build=app.Application.VersionBuild, fixtureClosed=true, activeUnchanged=true, result };
    }

    private static void Need(bool ok, string message)
    {
        if (!ok) throw new InvalidOperationException(message);
    }

    private static object Exercise(Document doc)
    {
        const double mm = 304.8, tol = 0.1/mm, angle = 0.0001;
        var key = doc.ProjectInformation.UniqueId;
        var level = new FilteredElementCollector(doc).OfClass(typeof(Level)).Cast<Level>().OrderBy(t=>t.Elevation).First();
        var type = new FilteredElementCollector(doc).OfClass(typeof(DuctType)).Cast<DuctType>()
            .First(t=>t.Shape==ConnectorProfileType.Rectangular &&
                t.RoutingPreferenceManager.PreferredJunctionType==PreferredJunctionType.Tap &&
                t.RoutingPreferenceManager.GetNumberOfRules(RoutingPreferenceRuleGroupType.Junctions)>0);
        var system = new FilteredElementCollector(doc).OfClass(typeof(MechanicalSystemType)).Cast<MechanicalSystemType>()
            .First(t=>t.SystemClassification==MEPSystemClassification.SupplyAir);
        var material = new FilteredElementCollector(doc).OfClass(typeof(DuctInsulationType)).FirstElementId();
        XYZ P(double x, double y=0) => new XYZ(x/mm,y/mm,level.Elevation+3000/mm);
        var a=P(0); var b=P(12000); var c=P(6000,6000);
        var fixedPoints = new[]{a,b,c};
        var far = new[]{P(-1500),P(13500),P(6000,7500)};
        var points = new[]{a,P(1500),P(3000),P(3000,2000),P(9000,2000),P(9000),P(10500),b};
        int[] Inventory() => new FilteredElementCollector(doc).WherePasses(new ElementMulticategoryFilter(
            new List<BuiltInCategory>{BuiltInCategory.OST_DuctCurves,BuiltInCategory.OST_DuctFitting,
            BuiltInCategory.OST_DuctInsulations})).WhereElementIsNotElementType()
            .ToElementIds().Select(i=>i.IntegerValue).OrderBy(i=>i).ToArray();
        ElementId Make(XYZ p,XYZ q,int width,int height)
        {
            var duct=Duct.Create(doc,system.Id,type.Id,level.Id,p,q);
            duct.get_Parameter(BuiltInParameter.RBS_CURVE_WIDTH_PARAM).Set(width/mm);
            duct.get_Parameter(BuiltInParameter.RBS_CURVE_HEIGHT_PARAM).Set(height/mm);
            return duct.Id;
        }
        Duct Get(ElementId id) => (Duct)doc.GetElement(id);
        Connector End(ElementId id, XYZ point) => PhysicalHvac.AtEnd(Get(id),point,tol);
        PortSnapshot Snap(Connector x) => PortSnapshot.Capture(x,key);
        var outer = new ElementId[3];
        Connector Outside(int i) => End(outer[i],fixedPoints[i]);
        void Attach(int i,ElementId inner) => Outside(i).ConnectTo(End(inner,fixedPoints[i]));
        void Insulate(ElementId id) => DuctInsulation.Create(doc,id,material,20/mm);
        bool Covered(ElementId id)
        {
            var ids=InsulationLiningBase.GetInsulationIds(doc,id);
            if (ids.Count!=1) return false;
            var insulation=(DuctInsulation)doc.GetElement(ids.Single());
            return insulation.HostElementId==id && insulation.GetTypeId()==material &&
                Math.Abs(insulation.Thickness-20/mm)<tol;
        }
        ElementId old=null, originalBranch=null, originalTap=null;
        using (var t=new Transaction(doc,"Three fixed ends"))
        {
            Need(t.Start()==TransactionStatus.Started,"Fixture start");
            t.SetFailureHandlingOptions(t.GetFailureHandlingOptions()
                .SetFailuresPreprocessor(new RvtMcp.Plugin.SafeFailuresPreprocessor()).SetClearAfterRollback(true));
            for(int i=0;i<3;i++) outer[i]=Make(far[i],fixedPoints[i],i==2?200:400,i==2?150:250);
            old=Make(a,b,400,250);
            originalBranch=Make(c,P(6000,450),200,150);
            doc.Regenerate();
            Attach(0,old); Attach(1,old); Attach(2,originalBranch);
            doc.Regenerate();
            originalTap=doc.Create.NewTakeoffFitting(End(originalBranch,P(6000,450)),Get(old)).Id;
            doc.Regenerate();
            foreach(var id in new[]{old,originalBranch,originalTap}) Insulate(id);
            Need(t.Commit()==TransactionStatus.Committed,"Fixture commit");
        }
        var before=Inventory();
        var plan = new FilteredElementCollector(doc).OfClass(typeof(ViewPlan)).Cast<ViewPlan>()
            .First(v=>!v.IsTemplate && v.ViewType==ViewType.FloorPlan && v.GenLevel.Id==level.Id);
        ElementId dimension = null;
        CheckedModelEdit.Run(doc,"Reference geometry",false,()=>{
            var references = new ReferenceArray();
            foreach (var x in new[]{0,6000,12000}) {
                var grid = Grid.Create(doc,Line.CreateBound(P(x,-2000),P(x,8000)));
                references.Append(new Reference(grid));
            }
            doc.Regenerate();
            dimension = doc.Create.NewDimension(plan,Line.CreateBound(P(0),P(12000)),references).Id;
        },()=>Need(((Dimension)doc.GetElement(dimension)).References.Size==3,"Missing dimension references"),null,null);
        AnnotationState Notes() => new AnnotationState(new[]{doc.GetElement(dimension)}.Where(e=>e!=null));
        var notes = Notes();
        var lossRejected = false;
        try {
            CheckedModelEdit.Run(doc,"Missing annotation control",false,()=>doc.Delete(dimension),()=>{
                if (notes.Differences(Notes(),tol).Any()) throw new InvalidOperationException("Lost dimension");
            },null,null);
        } catch(InvalidOperationException e) when(e.Message=="Lost dimension") { lossRejected=true; }
        Need(lossRejected && !notes.Differences(Notes(),tol).Any(),"Annotation rollback failed");
        var external=Enumerable.Range(0,3).Select(i=>Snap(Outside(i))).ToArray();
        var distant=Enumerable.Range(0,3).Select(i=>Snap(End(outer[i],far[i]))).ToArray();
        Need(external.All(x=>x.Complete && x.Peers.Length==1),"Initial joints incomplete");
        Need(JointCheck.Compare(external[0],external[0],tol,angle,peers:external[1].Peers).Contains("peers"),
            "Substituted peer accepted");
        Need(JointCheck.Compare(external[0],external[0],tol,angle,point:a+XYZ.BasisY).Contains("position"),
            "Shifted boundary accepted");
        Need(JointCheck.Compare(external[0],external[0],tol,angle,widthAxis:XYZ.BasisX).Contains("roll"),
            "Wrong roll accepted");
        var runs = new ElementId[7];
        var fittings = new ElementId[6];
        ElementId branch=null,tap=null;
        XYZ station=null;
        void Boundaries(bool restored)
        {
            var inside=restored ? new[]{old,old,originalBranch} : new[]{runs[0],runs[6],branch};
            for(int i=0;i<3;i++) {
                var actual=Snap(Outside(i));
                var target=Snap(End(inside[i],fixedPoints[i]));
                var differences=JointCheck.Compare(external[i],actual,tol,angle,
                        peers: restored ? null : new[]{target.Key})
                    .Concat(JointCheck.Mate(actual,target,tol,angle))
                    .Concat(JointCheck.Compare(distant[i],Snap(End(outer[i],far[i])),tol,angle)).ToArray();
                Need(differences.Length==0,"Boundary "+i+" "+string.Join(",",differences));
            }
        }
        void TapCheck(ElementId trunk,ElementId side,ElementId fitting,XYZ at)
        {
            var f=(FamilyInstance)doc.GetElement(fitting);
            var port=PhysicalHvac.Ports(Get(side)).Single(x=>PhysicalHvac.Peers(x).Any(y=>y.Owner.Id==fitting));
            var hostPort=PhysicalHvac.Ports(Get(trunk)).Single(x=>PhysicalHvac.Peers(x).Any(y=>y.Owner.Id==fitting));
            var diff=FittingCheck.Connections(f,new[]{port,hostPort},key,tol,angle)
                .Concat(TakeoffGeometry.Attachment(f,Get(trunk),port,at,XYZ.BasisY,tol)).ToArray();
            Need(diff.Length==0,"Tap "+string.Join(",",diff));
        }
        void Original()
        {
            Need(Inventory().SequenceEqual(before),"Rollback inventory");
            Boundaries(true);
            TapCheck(old,originalBranch,originalTap,P(6000));
            Need(new[]{old,originalBranch,originalTap}.All(Covered),"Rollback insulation");
        }
        Original();
        void Replace(bool omitCover)
        {
            Original();
            for(int i=0;i<3;i++) {
                var port=Outside(i);
                port.DisconnectFrom(PhysicalHvac.Peers(port).Single());
            }
            doc.Delete(new List<ElementId>{originalBranch,old,originalTap});
            doc.Regenerate();
            for(int i=0;i<7;i++) runs[i]=Make(points[i],points[i+1],i==0||i==6?400:500,250);
            branch=Make(c,P(6000,2450),200,150);
            doc.Regenerate();
            for(int i=0;i<6;i++) {
                var start=End(runs[i],points[i+1]);
                var finish=End(runs[i+1],points[i+1]);
                fittings[i]=(i==0||i==5 ? doc.Create.NewTransitionFitting(start,finish)
                    : doc.Create.NewElbowFitting(start,finish)).Id;
                doc.Regenerate();
            }
            Attach(0,runs[0]); Attach(1,runs[6]); Attach(2,branch);
            doc.Regenerate();
            var tip=End(branch,P(6000,2450));
            station=TakeoffGeometry.Approach(tip,Get(runs[3]),tol);
            tap=doc.Create.NewTakeoffFitting(tip,Get(runs[3])).Id;
            doc.Regenerate();
            foreach(var id in runs.Concat(fittings).Concat(new[]{branch})) Insulate(id);
            if(!omitCover) Insulate(tap);
        }
        // Length criterion for this fixture only. Check signed remaining length after both ends are trimmed.
        double Residual(int i)
        {
            var curve=((LocationCurve)Get(runs[i]).Location).Curve;
            var direction=(points[i+1]-points[i]).Normalize();
            return (curve.GetEndPoint(1)-curve.GetEndPoint(0)).DotProduct(direction);
        }
        void Verify(double minLength)
        {
            Boundaries(false);
            Need(!notes.Differences(Notes(),tol).Any(),"Dimension changed");
            Need(doc.GetElement(old)==null && doc.GetElement(originalBranch)==null &&
                doc.GetElement(originalTap)==null,"Old hosts survived");
            for(int i=0;i<7;i++) {
                var duct=Get(runs[i]);
                Need(duct.GetTypeId()==type.Id && duct.ReferenceLevel.Id==level.Id &&
                    duct.get_Parameter(BuiltInParameter.RBS_DUCT_SYSTEM_TYPE_PARAM).AsElementId()==system.Id &&
                    Math.Abs(duct.Width*mm-(i==0||i==6?400:500))<0.1 &&
                    Math.Abs(duct.Height*mm-250)<0.1,"Section or identity");
                Need(Residual(i)>minLength,"Insufficient straight length");
            }
            for(int i=0;i<6;i++) {
                var f=(FamilyInstance)doc.GetElement(fittings[i]);
                var ends=new[]{runs[i],runs[i+1]}.Select(id=>PhysicalHvac.Ports(Get(id))
                    .Single(x=>PhysicalHvac.Peers(x).Any(q=>q.Owner.Id==f.Id)));
                var diff=FittingCheck.Type(f,i==0||i==5?PartType.Transition:PartType.Elbow)
                    .Concat(FittingCheck.Connections(f,ends,key,tol,angle)).ToArray();
                Need(diff.Length==0,"Inline fitting "+i+" "+string.Join(",",diff));
            }
            Need(station.DistanceTo(P(6000,2000))<tol,"Wrong station");
            TapCheck(runs[3],branch,tap,station);
            Need(runs.Concat(fittings).Concat(new[]{branch,tap}).All(Covered),"Missing insulation");
        }

        var dry=CheckedModelEdit.Run(doc,"Three interfaces",true,()=>Replace(false),
            ()=>Verify(50/mm),Original,null);
        var failures=new List<string>();
        foreach(var test in new[]{"Missing insulation","Insufficient straight length"}) {
            try {
                CheckedModelEdit.Run(doc,"Reject invalid result",false,
                    ()=>Replace(test=="Missing insulation"),
                    ()=>Verify(test=="Missing insulation"?50/mm:1500/mm),null,null);
            } catch(InvalidOperationException error) when (error.Message==test) {
                failures.Add(test);
            }
            Original();
        }
        Need(failures.Count==2,"Both negative controls must reach verification");
        var write=CheckedModelEdit.Run(doc,"Rebuild in disposable project",false,()=>Replace(false),
            ()=>Verify(50/mm),null,null);
        Verify(50/mm);
        return new { dry=dry.Group.ToString(), final=write.Group.ToString(), rejected=failures.ToArray(),
            missingDimensionRolledBack=lossRejected, fixedJoints=outer.Length, elbowCount=4, transitions=2, insulatedHosts=15,
            runWidthsMm=runs.Select(i=>Math.Round(Get(i).Width*mm)).ToArray(),
            residualMm=Enumerable.Range(0,7).Select(i=>Math.Round(Residual(i)*mm,2)).ToArray(),
            takeoffOffsetMm=Math.Round(station.Y*mm), externalReadback=true };
    }
}
