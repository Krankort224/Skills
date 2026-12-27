# Fitting checks

[Contract](#contract) · [Purpose](#purpose) · [Inputs and outputs](#inputs-and-outputs) · [Implementation](#implementation) · [Adaptation and limits](#adaptation-and-limits) · [Check coverage](#check-coverage) · [Provenance](#provenance)

## Contract

| Field | Value |
| --- | --- |
| id | fitting-check |
| group | mep |
| language | csharp |
| runtime | Revit 2022.1 / C# |
| checks | runtime |
| dependencies | joint-check |
| mutation | read-only |
| purpose | Verify a fitting independently of the outer duct ends |
| result | Type, port pairing and section differences |
| transaction | None |

## Purpose

Verify a fitting independently of the outer duct ends.

## Inputs and outputs

Type compares the mechanical part kind and optional symbol ID. Connections checks an exact set of distinct adjacent ports in one document. Use the planned port identities, with one physical neighbor per fitting port. Length tolerance uses feet, angle uses radians.

## Implementation

```csharp
public static class FittingCheck
{
    public static string[] Type(FamilyInstance f, PartType expected, ElementId typeId = null)
    {
        var errors = new List<string>();
        if (!(f?.MEPModel is MechanicalFitting m) || m.PartType != expected) errors.Add("fitting kind");
        if (typeId != null && f?.GetTypeId() != typeId) errors.Add("fitting type");
        return errors.ToArray();
    }

    // One explicit expected adjacent port per fitting port. Caller supplies the reference frame.
    public static string[] Connections(FamilyInstance f, IEnumerable<Connector> expected,
        string key, double length, double angle)
    {
        JointCheck.Tolerances(length, angle);
        var errors = new List<string>();
        var wanted = expected.ToDictionary(p => PortSnapshot.PortKey(p, key));
        foreach (var p in PhysicalHvac.Ports(f)) {
            var other = PhysicalHvac.Peers(p);
            if (other.Length != 1) { errors.Add("peer count at " + p.Id); continue; }
            var id = PortSnapshot.PortKey(other[0], key);
            if (!wanted.TryGetValue(id, out var target) || !target.Owner.Document.Equals(f.Document)) {
                errors.Add("unexpected peer " + id);
                continue;
            }
            wanted.Remove(id);
            if (target.ConnectorType == ConnectorType.Curve) {
                if (!target.IsConnectedTo(p)) errors.Add("missing host link");
                continue;
            }
            errors.AddRange(JointCheck.Mate(PortSnapshot.Capture(p, key),
                PortSnapshot.Capture(target, key), length, angle).Select(x => id + " " + x));
        }
        errors.AddRange(wanted.Keys.Select(id => "missing " + id));
        return errors.ToArray();
    }
}
```

## Adaptation and limits

For a tee with assigned outlet roles, additionally compare ports by role via [joint-check](../core/joint-check.md). Check outer joints separately, whether free or connected. The host Curve link requires an independent [station check](takeoff-geometry.md).

## Check coverage

The [three-joint scenario](../../../tests/native-r47.cs) checks four embedded elbows, two transitions and both connections of a side tap. The [baseline](../../../tests/native-smoke.cs) checks a turn with free ends.

## Provenance

Derived from elbow and takeoff verification in Skills 55d3b3a. Removed the free outer ends requirement from the fitting check.
