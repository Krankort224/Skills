// blocks: checked-model-edit
public static class McpDynamicScript
{
    public static object Run(UIApplication app)
    {
        var doc = app.Application.NewProjectDocument(UnitSystem.Metric);
        if (doc == null) throw new InvalidOperationException("Could not create fixture.");
        bool close = true;
        try
        {
            if (doc.IsWorkshared || doc.IsReadOnly || doc.IsModifiable)
                throw new InvalidOperationException("Expected a standalone writable fixture.");
            ElementId id = null;
            void Need(bool ok) { if (!ok) throw new InvalidOperationException("Fixture assertion failed."); }
            void Create() { id = Level.Create(doc, 12.3456).Id; }
            void Present()
            {
                Need(!doc.IsModifiable && doc.GetElement(id) is Level level &&
                     Math.Abs(level.Elevation - 12.3456) < 1e-8);
            }
            void Absent() { Need(!doc.IsModifiable && id != null && doc.GetElement(id) == null); }
            var probe = CheckedModelEdit.Run(doc, "Probe", true, Create, Present, Absent, null);
            Need(probe.Transaction == TransactionStatus.Committed && probe.Group == TransactionStatus.RolledBack);

            bool rejected = false;
            try
            {
                CheckedModelEdit.Run(doc, "Reject", false, Create, () => {
                    Present(); throw new InvalidOperationException("reject fixture");
                }, null, null);
            }
            catch (InvalidOperationException e) when (e.Message == "reject fixture")
            {
                rejected = ((ModelEditReceipt)e.Data["ModelEditReceipt"]).Group == TransactionStatus.RolledBack;
            }
            Need(rejected);
            Absent();

            bool cancelled = false;
            int calls = 0;
            try
            {
                CheckedModelEdit.Run(doc, "Cancel", false, Create, Present, null,
                    () => { if (++calls == 2) throw new OperationCanceledException(); });
            }
            catch (OperationCanceledException e)
            {
                var r = (ModelEditReceipt)e.Data["ModelEditReceipt"];
                cancelled = r.Transaction == TransactionStatus.RolledBack && r.Group == TransactionStatus.RolledBack;
            }
            Need(cancelled);
            Absent();

            var write = CheckedModelEdit.Run(doc, "Write", false, Create, Present, null, null);
            Need(write.Transaction == TransactionStatus.Committed && write.Group == TransactionStatus.Committed);
            Present();
            return new { ok = true, build = app.Application.VersionBuild,
                gateway = typeof(RvtMcp.Plugin.SafeFailuresPreprocessor).Assembly.GetName().Version.ToString(),
                workshared = doc.IsWorkshared, rejected, cancelled,
                observations = probe.History.Concat(write.History).Select(h =>
                    new { h.Operation, returned = h.Returned.ToString(), current = h.Current.ToString() }).ToArray() };
        }
        catch (ModelEditFailure e) when (e.RequiresHost) { close = false; throw; }
        finally
        {
            if (close && !doc.Close(false)) throw new InvalidOperationException("Fixture close failed.");
        }
    }
}
