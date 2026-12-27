# Verify a port or a physical pair

[Contract](#contract) · [Purpose](#purpose) · [Inputs and outputs](#inputs-and-outputs) · [Implementation](#implementation) · [Adaptation and limits](#adaptation-and-limits) · [Check coverage](#check-coverage) · [Provenance](#provenance)

## Contract

| Field | Value |
| --- | --- |
| id | joint-check |
| group | core |
| language | csharp |
| runtime | Revit 2022.1 / C# |
| checks | runtime |
| dependencies | port-snapshot |
| mutation | read-only |
| purpose | Compare a port with its expected state and check joint geometry |
| result | Named differences, empty on agreement |
| transaction | None |

## Purpose

Compare a port with its expected state and check joint geometry.

## Inputs and outputs

Compare two snapshots of the same retained port. Defaults preserve its neighbor set and system. Pass an empty peers array for a free end or explicit replacement port keys. Set point for a new origin, alongAxis for sliding along the expected normal, normal and widthAxis for reorientation. Supply section as diameter or ordered width and height. Specify a system ID or expectUnassigned. Lengths use feet and angular tolerance uses radians.

## Implementation

```csharp
public static class JointCheck
{
    public static void Tolerances(double length, double angle)
    {
        if (!(length > 0 && length < double.PositiveInfinity && angle > 0 && angle < Math.PI / 2))
            throw new ArgumentOutOfRangeException("length", "Expected positive feet and an angle below pi/2.");
    }

    // Overrides apply only to the explicitly named fields.
    public static string[] Compare(PortSnapshot prior, PortSnapshot now, double length, double angle,
        XYZ point = null, bool alongAxis = false, XYZ normal = null, XYZ widthAxis = null,
        double[] section = null, string[] peers = null, bool checkSystem = true,
        int? systemId = null, bool expectUnassigned = false)
    {
        Tolerances(length, angle);
        if (!prior.Complete || !now.Complete)
            return new[] { "Incomplete port read" }.Concat(prior.Errors).Concat(now.Errors).ToArray();
        if ((systemId.HasValue && expectUnassigned) || (!checkSystem && (systemId.HasValue || expectUnassigned)))
            throw new ArgumentException("Conflicting system requirements.");
        var errors = new List<string>();
        if (prior.Key != now.Key || prior.OwnerUid != now.OwnerUid) errors.Add("identity");
        if (prior.Domain != now.Domain || prior.Kind != now.Kind) errors.Add("port kind");
        var delta = PortSnapshot.Vector(now.Origin) - (point ?? PortSnapshot.Vector(prior.Origin));
        var axis = normal ?? PortSnapshot.Vector(prior.BasisZ);
        var x = widthAxis ?? PortSnapshot.Vector(prior.BasisX);
        if (axis.IsZeroLength() || x.IsZeroLength()) throw new ArgumentException("Zero axis.");
        var cos = Math.Cos(angle);
        if ((alongAxis ? delta.CrossProduct(axis.Normalize()) : delta).GetLength() > length)
            errors.Add("position");
        if (axis.Normalize().DotProduct(PortSnapshot.Vector(now.BasisZ)) < cos) errors.Add("normal");
        if (now.Shape == "Rectangular" && normal == null && widthAxis == null &&
            PortSnapshot.Vector(prior.BasisY).DotProduct(PortSnapshot.Vector(now.BasisY)) < cos) errors.Add("height axis");
        if ((now.Shape == "Rectangular" || widthAxis != null) &&
            x.Normalize().DotProduct(PortSnapshot.Vector(now.BasisX)) < cos) errors.Add("roll");
        var target = section ?? (prior.Shape == "Round" ? new[] { 2 * prior.Radius } :
            new[] { prior.Width, prior.Height });
        if (target.Any(v => !(v > 0 && v < double.PositiveInfinity)) ||
            (target.Length != 1 && target.Length != 2))
            throw new ArgumentException("Specify a diameter or ordered width and height.");
        if (target.Length == 1 ? now.Shape != "Round" || Math.Abs(2 * now.Radius - target[0]) > length :
            now.Shape != "Rectangular" || Math.Abs(now.Width - target[0]) > length ||
            Math.Abs(now.Height - target[1]) > length) errors.Add("section");
        if (checkSystem && now.SystemId != (expectUnassigned ? (int?)null : systemId ?? prior.SystemId))
            errors.Add("system");
        if (!(peers ?? prior.Peers).OrderBy(k => k, StringComparer.Ordinal).SequenceEqual(now.Peers))
            errors.Add("peers");
        return errors.ToArray();
    }

    public static string[] Mate(PortSnapshot a, PortSnapshot b, double length, double angle,
        XYZ expectedGap = null)
    {
        Tolerances(length, angle);
        if (!a.Complete || !b.Complete) return new[] { "incomplete joint" };
        var errors = new List<string>();
        if (a.Kind != "End" || b.Kind != "End") errors.Add("expected End ports");
        if (a.DocumentKey != b.DocumentKey || a.OwnerId == b.OwnerId ||
            !a.Peers.SequenceEqual(new[] { b.Key }) || !b.Peers.SequenceEqual(new[] { a.Key }))
            errors.Add("physical pair");
        var gap = PortSnapshot.Vector(b.Origin) - PortSnapshot.Vector(a.Origin);
        if (gap.DistanceTo(expectedGap ?? XYZ.Zero) > length) errors.Add("gap");
        double Dot(double[] u, double[] v) => PortSnapshot.Vector(u).DotProduct(PortSnapshot.Vector(v));
        var cos = Math.Cos(angle);
        if (Dot(a.BasisZ, b.BasisZ) > -cos) errors.Add("opposed normals");
        if (a.Shape != b.Shape) errors.Add("shape");
        else if (a.Shape == "Round") {
            if (Math.Abs(2 * (a.Radius - b.Radius)) > length) errors.Add("diameter");
        } else {
            bool aligned = Math.Abs(Dot(a.BasisX, b.BasisX)) >= cos && Math.Abs(Dot(a.BasisY, b.BasisY)) >= cos;
            bool crossed = Math.Abs(Dot(a.BasisX, b.BasisY)) >= cos && Math.Abs(Dot(a.BasisY, b.BasisX)) >= cos;
            if (!aligned && !crossed) errors.Add("section axes");
            if (Math.Abs(a.Width - (crossed ? b.Height : b.Width)) > length ||
                Math.Abs(a.Height - (crossed ? b.Width : b.Height)) > length) errors.Add("section");
        }
        return errors.ToArray();
    }
}
```

## Adaptation and limits

Mate checks two current opposing End ports, including reciprocal links and a specified B minus A gap. For side attachments resolve the host through physical peers and check the fitting itself. A duct Curve origin may move. Compare does not infer replacement identities, decide rollback or equate physical connection with system membership.

## Check coverage

The [three-joint scenario](../../../tests/native-r47.cs) checks fixed joints after replacement, peer substitutions, and rejection for roll or position differences. The [baseline](../../../tests/native-smoke.cs) also covers free and sliding ends.

## Provenance

Extracted common checks from Skills 55d3b3a. The original fitting and accessory validators required a fixed scenario. These methods expose expected port changes separately from connection geometry.
