// Compile together with the canonical checked-model-edit implementation, without Revit.
using System;
using System.Collections.Generic;
using System.Linq;

namespace RvtMcp.Plugin { public class SafeFailuresPreprocessor { } }
public enum TransactionStatus { Uninitialized, Started, Committed, RolledBack, Pending }
public class Document
{
    public bool IsReadOnly, IsModifiable, FailRollback, FailRead;
    public TransactionStatus Returned = TransactionStatus.Committed;
    public TransactionStatus Current = TransactionStatus.Committed;
    public TransactionStatus Final = TransactionStatus.Committed;
    public readonly List<string> Events = new List<string>();
}
public class Options
{
    public void SetFailuresPreprocessor(object handler) { }
    public void SetClearAfterRollback(bool enabled) { }
}
public class Transaction
{
    protected Document doc;
    protected TransactionStatus state;
    public Transaction(Document document, string name) { doc = document; }
    public TransactionStatus Start() { return state = TransactionStatus.Started; }
    public TransactionStatus Commit() { state = doc.Current; return doc.Returned; }
    public TransactionStatus GetStatus()
    {
        if (doc.FailRead && state == TransactionStatus.Committed)
            throw new InvalidOperationException("status query");
        return state;
    }
    public TransactionStatus RollBack()
    {
        doc.Events.Add(GetType().Name + ".rollback");
        if (doc.FailRollback) throw new InvalidOperationException("cleanup");
        return state = TransactionStatus.RolledBack;
    }
    public void Dispose() { doc.Events.Add(GetType().Name + ".dispose"); }
    public Options GetFailureHandlingOptions() => new Options();
    public void SetFailureHandlingOptions(Options options) { }
}
public class TransactionGroup : Transaction
{
    public TransactionGroup(Document doc, string name) : base(doc, name) { }
    public TransactionStatus Assimilate()
    {
        doc.Events.Add("assimilate");
        state = doc.Final;
        return TransactionStatus.Committed;
    }
}

public static class TransactionChecks
{
    static void Require(bool ok, string reason)
    {
        if (!ok) throw new Exception(reason);
    }
    static ModelEditReceipt Run(Document d, bool probe=false, bool reject=false, int cancel=0)
    {
        int checks = 0;
        return CheckedModelEdit.Run(d, "test", probe, () => d.Events.Add("write"),
            () => { d.Events.Add("verify"); if (reject) throw new InvalidOperationException("verification"); },
            () => d.Events.Add("restored"),
            () => { if (++checks == cancel) throw new OperationCanceledException(); });
    }
    static T Failure<T>(Action action) where T : Exception
    {
        try { action(); }
        catch (T e) { return e; }
        throw new Exception("Expected " + typeof(T).Name);
    }
    public static void Test()
    {
        Require(Attribute.IsDefined(typeof(ModelEditReceipt), typeof(SerializableAttribute)) &&
            Attribute.IsDefined(typeof(ModelEditReceipt.Observation), typeof(SerializableAttribute)), "receipt metadata");
        var d = new Document();
        var write = Run(d);
        Require(write.History.Count == 4 && write.History.All(h => h.Returned == h.Current) &&
            write.Group == TransactionStatus.Committed && d.Events.Contains("assimilate"), "write");
        d = new Document();
        Require(Run(d, probe:true).Group == TransactionStatus.RolledBack &&
            d.Events.Take(4).SequenceEqual(new[]{"write","verify","TransactionGroup.rollback","restored"}), "probe");
        foreach (int checkpoint in new[]{1,2,3})
        {
            d = new Document();
            Failure<OperationCanceledException>(() => Run(d, cancel:checkpoint));
            Require(checkpoint == 1 ? d.Events.Count == 0 :
                d.Events.Contains("TransactionGroup.rollback") && !d.Events.Contains("assimilate"), "cancel");
        }
        d = new Document { Current = TransactionStatus.RolledBack };
        var failure = Failure<InvalidOperationException>(() => Run(d));
        var receipt = (ModelEditReceipt)failure.Data["ModelEditReceipt"];
        Require(receipt.History[2].Returned == TransactionStatus.Committed &&
            receipt.History[2].Current == TransactionStatus.RolledBack &&
            !d.Events.Contains("verify") && !d.Events.Contains("assimilate"), "child mismatch");
        d = new Document { Final = TransactionStatus.RolledBack };
        failure = Failure<InvalidOperationException>(() => Run(d));
        Require(((ModelEditReceipt)failure.Data["ModelEditReceipt"]).Group == TransactionStatus.RolledBack,
            "group mismatch");
        foreach (var pending in new[]{
            new Document { Returned=TransactionStatus.Pending, Current=TransactionStatus.Pending },
            new Document { Current=TransactionStatus.Pending },
            new Document { Returned=TransactionStatus.Pending },
            new Document { FailRead=true }})
        {
            var hold = Failure<ModelEditFailure>(() => Run(pending));
            Require(hold.RequiresHost && hold.Child != null && hold.Parent != null &&
                pending.Events.SequenceEqual(new[]{"write"}), "host retention");
        }
        d = new Document { FailRollback=true };
        var error = Failure<ModelEditFailure>(() => Run(d, reject:true));
        Require(error.InnerExceptions.Select(e => e.Message).SequenceEqual(new[]{"verification","cleanup"}) &&
            error.RequiresHost && error.Receipt.Group == TransactionStatus.Started &&
            !d.Events.Any(s => s.EndsWith(".dispose")), "cleanup errors");
    }
}
