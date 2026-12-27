# Takeoff alignment and station

[Contract](#contract) · [Purpose](#purpose) · [Inputs and outputs](#inputs-and-outputs) · [Implementation](#implementation) · [Adaptation and limits](#adaptation-and-limits) · [Check coverage](#check-coverage) · [Provenance](#provenance)

## Contract

| Field | Value |
| --- | --- |
| id | takeoff-geometry |
| group | mep |
| language | csharp |
| runtime | Revit 2022.1 / C# |
| checks | runtime |
| dependencies | physical-hvac |
| mutation | read-only |
| purpose | Locate a perpendicular approach and check the actual takeoff |
| result | Station on the host axis and measured attachment errors |
| transaction | None |

## Purpose

Locate a perpendicular approach and check the actual takeoff.

## Inputs and outputs

Approach resolves a free duct end against the interior of a straight duct axis. After installation, pass the intended station and direction from the axis toward the branch, plus the actual fitting and branch connector. Tolerance uses feet.

## Implementation

```csharp
public static class TakeoffGeometry
{
    private static Line Axis(Duct host) =>
        (host.Location as LocationCurve)?.Curve as Line ??
            throw new ArgumentException("A straight host is required.");

    public static XYZ Approach(Connector branch, Duct host, double tolerance)
    {
        if (!(tolerance > 0 && tolerance < double.PositiveInfinity))
            throw new ArgumentOutOfRangeException(nameof(tolerance));
        if (!(branch.Owner is Duct duct) || duct.Id == host.Id || !duct.Document.Equals(host.Document) ||
            branch.Domain != Domain.DomainHvac || branch.ConnectorType != ConnectorType.End || branch.IsConnected)
            throw new InvalidOperationException("Expected a free branch end.");
        var axis = Axis(host);
        var start = axis.GetEndPoint(0);
        var station = (branch.Origin - start).DotProduct(axis.Direction);
        var hit = start + axis.Direction * station;
        var approach = hit - branch.Origin;
        var direction = branch.CoordinateSystem.BasisZ;
        if (station <= tolerance || station >= axis.Length - tolerance ||
            approach.DotProduct(direction) <= tolerance || approach.CrossProduct(direction).GetLength() > tolerance)
            throw new InvalidOperationException("Approach misses the usable host axis.");
        return hit;
    }

    public static string[] Attachment(FamilyInstance fitting, Duct host, Connector branch,
        XYZ station, XYZ outward, double tolerance)
    {
        if (!(tolerance > 0 && tolerance < double.PositiveInfinity) || outward.IsZeroLength())
            throw new ArgumentException("A positive tolerance and outward direction are required.");
        var axis = Axis(host);
        var errors = new List<string>();
        if (axis.Distance(station) > tolerance) errors.Add("station off host");
        var ports = PhysicalHvac.Ports(fitting);
        if (ports.Length != 2) return new[] { "takeoff port count" };
        bool onDuct = false, onBranch = false;
        foreach (var p in ports) {
            var peers = PhysicalHvac.Peers(p);
            if (peers.Length != 1) { errors.Add("takeoff neighbor count"); continue; }
            var q = peers[0];
            if (q.Owner.Id == host.Id && q.ConnectorType == ConnectorType.Curve &&
                q.Owner.Document.Equals(host.Document)) onDuct = true;
            if (p.IsConnectedTo(branch)) {
                onBranch = true;
                if ((p.Origin - station).DotProduct(outward.Normalize()) <= tolerance)
                    errors.Add("attachment side");
            }
            if (Math.Abs((p.Origin - station).DotProduct(axis.Direction)) > tolerance)
                errors.Add("fitting station " + p.Id);
        }
        if (!onDuct) errors.Add("host");
        if (!onBranch) errors.Add("branch");
        return errors.ToArray();
    }
}
```

## Adaptation and limits

For perpendicular taps with aligned port stations only. Check system compatibility, routing, full fitting footprint, rectangular orientation and remote ends separately. Use the fitting’s own ports. The host Curve origin may move when the duct length changes.

## Check coverage

The [baseline scenario](../../../tests/native-smoke.cs) checks a rectangular branch into a round riser and rejection of the wrong side and an occupied port. The [three-joint scenario](../../../tests/native-r47.cs) covers a rectangular trunk.

## Provenance

Generalized the straight, perpendicular approach from Skills 55d3b3a and the measured fitting station check from the continuous duct experiments.
