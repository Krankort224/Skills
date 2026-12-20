# Physical port snapshot

[Contract](#contract) · [Purpose](#purpose) · [Inputs and outputs](#inputs-and-outputs) · [Implementation](#implementation) · [Adaptation and limits](#adaptation-and-limits) · [Verification](#verification) · [Provenance](#provenance)

## Contract

| Field | Value |
| --- | --- |
| id | port-snapshot |
| group | core |
| status | reviewed |
| language | csharp |
| runtime | Revit 2022.1 / C# |
| verification | runtime |
| dependencies | physical-hvac |
| mutation | read-only |
| purpose | Capture a physical HVAC port before regeneration |
| result | Detached coordinates, section, system, peers and read errors |
| transaction | None |

## Purpose

Capture a physical HVAC port before regeneration.

## Inputs and outputs

Supply the same document namespace used by [physical-connectors](physical-connectors.md). Use a unique session/document key even for two copies of a project. Coordinates and lengths use internal feet. Rectangular dimensions follow local X and Y. Round ports store radius. A successfully read null system means unassigned.

## Implementation

```csharp
public sealed class PortSnapshot
{
    private PortSnapshot() { }
    public string DocumentKey, OwnerUid, Domain, Kind, Shape;
    public int OwnerId, ConnectorId;
    public double[] Origin, BasisX, BasisY, BasisZ;
    public double Width, Height, Radius;
    public int? SystemId;
    public bool? Connected;
    public string[] Peers = new string[0];
    public readonly List<string> Errors = new List<string>();
    public bool Complete => Errors.Count == 0;
    public string Key => DocumentKey + ":" + OwnerId + ":" + ConnectorId;

    public static double[] Values(XYZ p) => new[] { p.X, p.Y, p.Z };
    public static XYZ Vector(double[] p) => new XYZ(p[0], p[1], p[2]);
    public static string PortKey(Connector c, string documentKey) =>
        documentKey + ":" + c.Owner.Id.IntegerValue + ":" + c.Id;

    public static PortSnapshot Capture(Connector c, string documentKey)
    {
        if (string.IsNullOrWhiteSpace(documentKey) || c == null)
            throw new ArgumentException("Supply a port and a unique document namespace.");
        var p = new PortSnapshot { DocumentKey = documentKey };
        void Read(string name, Action action)
        {
            try { action(); }
            catch (Exception e) { p.Errors.Add(name + ": " + e.Message); }
        }
        Read("identity", () => {
            p.OwnerId = c.Owner.Id.IntegerValue;
            p.OwnerUid = c.Owner.UniqueId;
            p.ConnectorId = c.Id;
            p.Domain = c.Domain.ToString();
            p.Kind = c.ConnectorType.ToString();
            if (c.Domain != Autodesk.Revit.DB.Domain.DomainHvac ||
                (c.ConnectorType != ConnectorType.End && c.ConnectorType != ConnectorType.Curve &&
                 c.ConnectorType != ConnectorType.Physical))
                p.Errors.Add("Unsupported physical HVAC port.");
        });
        Read("origin", () => p.Origin = Values(c.Origin));
        Read("frame", () => {
            var f = c.CoordinateSystem;
            p.BasisX = Values(f.BasisX);
            p.BasisY = Values(f.BasisY);
            p.BasisZ = Values(f.BasisZ);
        });
        Read("section", () => {
            p.Shape = c.Shape.ToString();
            if (c.Shape == ConnectorProfileType.Round) p.Radius = c.Radius;
            else if (c.Shape == ConnectorProfileType.Rectangular) {
                p.Width = c.Width;
                p.Height = c.Height;
            }
            else p.Errors.Add("Unsupported section " + p.Shape);
            if (p.Shape == "Round" ? !(p.Radius > 0) : !(p.Width > 0 && p.Height > 0))
                p.Errors.Add("Invalid dimensions.");
        });
        Read("system", () => p.SystemId = c.MEPSystem?.Id.IntegerValue);
        Read("links", () => {
            p.Connected = c.IsConnected;
            var neighbors = PhysicalHvac.Peers(c);
            p.Peers = neighbors.Select(q => PortKey(q, documentKey)).OrderBy(k => k, StringComparer.Ordinal).ToArray();
            if (p.Connected.Value != (neighbors.Length > 0) ||
                neighbors.Any(q => !q.Owner.Document.Equals(c.Owner.Document) || !q.IsConnectedTo(c)))
                p.Errors.Add("Inconsistent physical links.");
        });
        return p;
    }
}
```

## Adaptation and limits

No live connector, element or document is retained. Treat the returned values and arrays as immutable. Reject incomplete reads for verification. Reacquire ports after regeneration and map replacements explicitly. The key identifies one port in the supplied namespace, not its successor after replacement.

## Verification

Verified retained valve ports, replacement neighbor expectations and branch snapshots across regeneration and rollback. [Native evidence](../../../evidence/revit-2022-mcp-smoke.json)

## Provenance

Extracted from the connector snapshots of the valve, takeoff and direct terminal implementations in Skills 55d3b3a. Added document scoping, local axes and field-level diagnostics.
