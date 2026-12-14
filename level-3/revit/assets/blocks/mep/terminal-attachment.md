# Direct duct attachment

[Contract](#contract) · [Purpose](#purpose) · [Inputs and outputs](#inputs-and-outputs) · [Implementation](#implementation) · [Adaptation and limits](#adaptation-and-limits) · [Verification](#verification) · [Provenance](#provenance)

## Contract

| Field | Value |
| --- | --- |
| id | terminal-attachment |
| group | mep |
| status | reviewed |
| language | csharp |
| runtime | Revit 2022.1 / C# |
| verification | runtime |
| dependencies | physical-hvac |
| mutation | document-write |
| purpose | Inspect or restore a terminal’s direct physical attachment |
| result | Host peer or verified End to Curve connection |
| transaction | Caller for attachment |

## Purpose

Inspect or restore a terminal’s direct physical attachment.

## Inputs and outputs

End and HostPort are read-only. Attach requires a caller-owned transaction and a free terminal. The caller controls cut parameters, duct rotation, positions, boundaries and the sequence of independent attachments.

## Implementation

```csharp
public static class TerminalAttachment
{
    public static Connector End(FamilyInstance terminal)
    {
        var p = PhysicalHvac.Ports(terminal).Single();
        if (terminal.Category?.Id.IntegerValue != (int)BuiltInCategory.OST_DuctTerminal ||
            terminal.Host != null || terminal.HostFace != null || !(terminal.Location is LocationPoint) ||
            p.ConnectorType != ConnectorType.End)
            throw new InvalidOperationException("Expected an unhosted terminal with one physical end.");
        return p;
    }

    public static Connector HostPort(FamilyInstance terminal, Duct duct)
    {
        var end = End(terminal);
        var q = PhysicalHvac.Peers(end).Single();
        if (!terminal.Document.Equals(duct.Document) || q.Owner.Id != duct.Id ||
            q.ConnectorType != ConnectorType.Curve || !q.IsConnectedTo(end))
            throw new InvalidOperationException("Wrong direct terminal attachment.");
        return q;
    }

    public static void Attach(FamilyInstance terminal, Duct duct)
    {
        var doc = terminal.Document;
        if (!doc.IsModifiable || !doc.Equals(duct.Document) || End(terminal).IsConnected)
            throw new InvalidOperationException("Expected a free terminal in the target transaction.");
        var id = terminal.Id;
        var host = duct.Id;
        if (!MechanicalUtils.ConnectAirTerminalOnDuct(doc, id, host))
            throw new InvalidOperationException("Direct connection rejected.");
        doc.Regenerate();
        HostPort((FamilyInstance)doc.GetElement(id), (Duct)doc.GetElement(host));
    }
}
```

## Adaptation and limits

Use [direct connection checks](../../../references/installation-and-joints.md#direct-air-terminals-on-round-ducts) to confirm position, orientation, flow and editability after commit. Attachment can project the terminal to another side.

## Verification

Verified direct attachments on split and standalone round risers and editability after reattachment. [Native evidence](../../../evidence/revit-2022-mcp-air-terminals.json)

## Provenance

Extracted the direct attachment contract from Skills 55d3b3a. The caller chooses whether to edit the duct at all.
