# Dependent annotation state

[Contract](#contract) · [Purpose](#purpose) · [Inputs and outputs](#inputs-and-outputs) · [Implementation](#implementation) · [Adaptation and limits](#adaptation-and-limits) · [Verification](#verification) · [Provenance](#provenance)

## Contract

| Field | Value |
| --- | --- |
| id | annotation-state |
| group | views |
| status | reviewed |
| language | csharp |
| runtime | Revit 2022.1 / C# |
| verification | runtime |
| dependencies | none |
| mutation | read-only |
| purpose | Detect lost tags, shifted heads and changed dimension references |
| result | Read-only baseline and annotation differences |
| transaction | None |

## Purpose

Detect lost tags, shifted heads and changed dimension references.

## Inputs and outputs

Supply a unique set of tags and dimensions from one document or query the reported dependents of an owner. Compare before and after in that same document. Tolerance uses feet.

## Implementation

```csharp
public sealed class AnnotationState
{
    private readonly Dictionary<int, string[]> targets = new Dictionary<int, string[]>();
    private readonly Dictionary<int, XYZ> heads = new Dictionary<int, XYZ>();
    private readonly Dictionary<int, string[]> references = new Dictionary<int, string[]>();

    public AnnotationState(IEnumerable<Element> annotations)
    {
        Document source = null;
        foreach (var e in annotations) {
            if (source == null) source = e.Document;
            if (!source.Equals(e.Document)) throw new ArgumentException("Mixed documents.");
            if (e is IndependentTag tag) {
                heads.Add(e.Id.IntegerValue, tag.TagHeadPosition);
                targets.Add(e.Id.IntegerValue,tag.GetTaggedReferences()
                    .Select(r => r.ConvertToStableRepresentation(e.Document)).OrderBy(s => s, StringComparer.Ordinal).ToArray());
            }
            else if (e is Dimension dim) references.Add(e.Id.IntegerValue,
                dim.References.Cast<Reference>().Select(r => r.ConvertToStableRepresentation(e.Document)).ToArray());
            else throw new ArgumentException("Expected tags and dimensions only.");
        }
    }

    public static AnnotationState Dependents(Element owner) =>
        new AnnotationState(owner.GetDependentElements(null).Select(id => owner.Document.GetElement(id))
            .Where(e => e is IndependentTag || e is Dimension));

    public string[] Differences(AnnotationState actual, double tolerance)
    {
        if (!(tolerance > 0 && tolerance < double.PositiveInfinity)) throw new ArgumentOutOfRangeException();
        var errors = new List<string>();
        foreach (var id in heads.Keys.Union(actual.heads.Keys))
            if (!heads.ContainsKey(id) || !actual.heads.ContainsKey(id) ||
                !targets[id].SequenceEqual(actual.targets[id]) ||
                heads[id].DistanceTo(actual.heads[id]) > tolerance) errors.Add("tag " + id);
        foreach (var id in references.Keys.Union(actual.references.Keys))
            if (!references.ContainsKey(id) || !actual.references.ContainsKey(id) ||
                !references[id].SequenceEqual(actual.references[id])) errors.Add("dimension " + id);
        return errors.ToArray();
    }
}
```

## Adaptation and limits

For exact preservation. Use explicit annotation sets if dependency discovery is incomplete. For remapped targets or layout acceptance verify target references, values, leaders and rendered placement separately.

## Verification

Detected deletion of a three-reference dimension and confirmed rollback. Tag changes and linked references still require separate native tests. [Native evidence](../../../evidence/revit-2022-mcp-r47.json)

## Provenance

Extracted the independent annotation comparison from Skills 55d3b3a. The old terminal test had no project annotations.
