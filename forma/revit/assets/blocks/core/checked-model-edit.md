# Verified model edits and rollback

[Contract](#contract) · [Purpose](#purpose) · [Inputs and outputs](#inputs-and-outputs) · [Implementation](#implementation) · [Adaptation and limits](#adaptation-and-limits) · [Check coverage](#check-coverage) · [Provenance](#provenance)

## Contract

| Field | Value |
| --- | --- |
| id | checked-model-edit |
| group | core |
| language | csharp |
| runtime | Revit 2022.1 / rvt-mcp / C# |
| checks | runtime |
| dependencies | none |
| mutation | document-write |
| purpose | Verify a real write or a rollback probe |
| result | Group and transaction receipt |
| transaction | Both modes commit a child, dryRun=true rolls back the group |

## Purpose

Runs one operation in a child transaction and verifies it inside a transaction group. In a dry run, the child transaction commits natively, then the group rolls back and a separate check verifies the original state.

## Inputs and outputs

Supply a verified document, operation name, mode, and callbacks for writing and verification. Pass `verifyRollback` for a dry run. `checkCancellation` checks the cancellation signal and throws an exception when cancellation is requested. In a long operation, call it between elements as well.

For example, `CheckedModelEdit.Run(doc, "Probe", true, edit, verify, restored, cancel)` needs write and rollback permission. For read-only discovery call the inspection function directly or use [Python preflight](transaction-receipt.md).

`History` records returned and current statuses per operation, including cleanup. A null value means no return or failed observation. `Transaction` and `Group` retain the latest observed states. A single resolved failure keeps its original exception type with the receipt in `Data["ModelEditReceipt"]`. Catch `ModelEditFailure` for multiple failures or retained handles. Inspect its `Receipt` and `InnerExceptions` in order, starting with the original failure.

## Implementation

```csharp
[Serializable]
public sealed class ModelEditReceipt
{
    public readonly bool DryRun;
    public TransactionStatus Transaction { get; internal set; }
    public TransactionStatus Group { get; internal set; }
    public readonly List<Observation> History = new List<Observation>();
    [Serializable]
    public sealed class Observation
    {
        public string Operation;
        public TransactionStatus? Returned, Current;
    }
    public ModelEditReceipt(bool dryRun) { DryRun = dryRun; }
}

// An unresolved edit must reach a host owner that can retain live handles.
public sealed class ModelEditFailure : AggregateException
{
    public readonly ModelEditReceipt Receipt;
    public readonly Transaction Child;
    public readonly TransactionGroup Parent;
    public bool RequiresHost => Child != null || Parent != null;

    public ModelEditFailure(ModelEditReceipt receipt, List<Exception> errors,
        Transaction child, TransactionGroup parent)
        : base("Model edit failed. Inspect receipt and cleanup errors.", errors)
    {
        Receipt = receipt;
        Child = child;
        Parent = parent;
    }
}

public static class CheckedModelEdit
{
    public static ModelEditReceipt Run(
        Document doc, string label, bool dryRun, Action mutate, Action verify,
        Action verifyRollback, Action checkCancellation)
    {
        if (doc == null || doc.IsReadOnly || doc.IsModifiable)
            throw new InvalidOperationException("A writable document outside a transaction is required.");
        if (string.IsNullOrWhiteSpace(label) || mutate == null || verify == null)
            throw new ArgumentException("A label, mutation and post-commit verification are required.");
        if (dryRun && verifyRollback == null)
            throw new ArgumentException("Provide a rollback readback for the dry run.");

        checkCancellation?.Invoke();
        var receipt = new ModelEditReceipt(dryRun);
        var errors = new List<Exception>();
        TransactionGroup group = null;
        Transaction child = null;
        bool hold = false, groupRollbackAttempted = false;

        void Step(bool inner, string name, Func<TransactionStatus> operation, TransactionStatus expected)
        {
            var entry = new ModelEditReceipt.Observation { Operation = name };
            receipt.History.Add(entry);
            try { entry.Returned = operation(); }
            finally
            {
                try
                {
                    var state = inner ? child.GetStatus() : group.GetStatus();
                    entry.Current = state;
                    if (inner) receipt.Transaction = state;
                    else receipt.Group = state;
                    if (entry.Returned == TransactionStatus.Pending ||
                        (state != TransactionStatus.Started && state != TransactionStatus.Uninitialized &&
                         state != TransactionStatus.Committed && state != TransactionStatus.RolledBack))
                        hold = true;
                }
                catch (Exception readError) { errors.Add(readError); hold = true; }
            }
            if (entry.Returned != expected || entry.Current != expected)
                throw new InvalidOperationException(name + " returned " + entry.Returned +
                    ", current " + (entry.Current?.ToString() ?? "unknown") + ", expected " + expected);
        }

        void UndoGroup()
        {
            groupRollbackAttempted = true;
            Step(false, "group rollback", () => group.RollBack(), TransactionStatus.RolledBack);
        }
        void Cleanup(Action action)
        {
            try { action(); }
            catch (Exception error) { errors.Add(error); }
        }

        try
        {
            group = new TransactionGroup(doc, label);
            Step(false, "group start", () => group.Start(), TransactionStatus.Started);
            child = new Transaction(doc, label);
            Step(true, "child start", () => child.Start(), TransactionStatus.Started);
            var options = child.GetFailureHandlingOptions();
            options.SetFailuresPreprocessor(new RvtMcp.Plugin.SafeFailuresPreprocessor());
            options.SetClearAfterRollback(true);
            child.SetFailureHandlingOptions(options);
            mutate();
            checkCancellation?.Invoke();
            Step(true, "child commit", () => child.Commit(), TransactionStatus.Committed);
            verify();
            checkCancellation?.Invoke();
            if (dryRun)
            {
                UndoGroup();
                verifyRollback();
            }
            else Step(false, "group assimilate", () => group.Assimilate(), TransactionStatus.Committed);
        }
        catch (Exception primary)
        {
            errors.Insert(0, primary);
            if (!hold && receipt.Transaction == TransactionStatus.Started)
                Cleanup(() => Step(true, "child rollback", () => child.RollBack(), TransactionStatus.RolledBack));
            if (receipt.Transaction == TransactionStatus.Started) hold = true;
            if (!hold && !groupRollbackAttempted && receipt.Group == TransactionStatus.Started)
                Cleanup(UndoGroup);
            if (receipt.Group == TransactionStatus.Started) hold = true;
        }

        if (!hold)
        {
            if (child != null) Cleanup(() => { child.Dispose(); child = null; });
            if (group != null) Cleanup(() => { group.Dispose(); group = null; });
        }
        if (errors.Count == 0) return receipt;
        if (!hold && child == null && group == null && errors.Count == 1)
        {
            try { errors[0].Data["ModelEditReceipt"] = receipt; }
            catch (Exception attachmentError)
            {
                errors.Add(attachmentError);
                throw new ModelEditFailure(receipt, errors, null, null);
            }
            System.Runtime.ExceptionServices.ExceptionDispatchInfo.Capture(errors[0]).Throw();
        }
        throw new ModelEditFailure(receipt, errors, child, group);
    }
}
```

## Adaptation and limits

Call with a writable document outside an open transaction. Keep all callbacks scoped to that document. External files, saving and synchronization require separate contracts. Read the document independently after a successful write.

The implementation requires `RvtMcp.Plugin.SafeFailuresPreprocessor`. Adapt and verify failure handling before using another host. If `RequiresHost` is true, retain the exception and its `Child` and `Parent` handles in the owning host. Suspend writes and document closure. Resolve [Pending or unknown states](../../../references/transactions.md) in the host's supported failure-processing lifecycle, then check both statuses before completing cleanup. A serialized error cannot transfer live ownership. Use a host that can retain this state if asynchronous processing is possible. Verify worksharing ownership separately after rollback.

## Check coverage

The [standalone transaction fixture](../../../tests/native-transaction.cs) exercises a disposable level. [Offline doubles](../../../tests/transaction-doubles.cs) exercise status disagreement, Pending, cancellation and cleanup failures. The [baseline scenario](../../../tests/native-smoke.cs) checks successful commit, dry-run rollback, rollback after a failed check and cancellation before commit.

## Provenance

Imported from the local `revit-mcp` skill on 2026-11-12, source path `assets/blocks/core/checked-model-edit.md`. Original block ID `mcp-checked-model-edit`. Original Markdown SHA-256 `9a9c655f0d5354bfee19aff1c379e7eda34c311a49f1a2adc4a1aec162c87ed4`.

Adapted the imported wrapper to compare native statuses, retain unresolved handles and preserve cleanup failures. Requalify the changed source against the target host.
