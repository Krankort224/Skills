# Block catalog

Derived from block contracts by `scripts/check_library.py --catalog`.
C# snippets are not compiled or syntax-checked offline.

## core

| Block | Language | Purpose | Result | Mutation | Transaction | Dependencies | Runtime | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [bounded-graph](core/bounded-graph.md) | python | Traverse a finite graph | Reachability, owners and caps | read-only | None | none | Python 2.7 or 3 | offline | reviewed |
| [checked-model-edit](core/checked-model-edit.md) | csharp | Verify after native commit | Group and transaction receipt | document-write | Owns group and transaction | none | Revit 2022.1 / rvt-mcp / C# | runtime | reviewed |
| [clr-property-access](core/clr-property-access.md) | python | Resolve a CLR getter | Value and failure stage | read-only | None | none | Revit 2022 / Dynamo 2.12 / IronPython 2.7; Python 3 CLR requires separate verification | offline | reviewed |
| [coordinate-frames](core/coordinate-frames.md) | python | Transform points, axes and boxes | Coordinates in target frame | read-only | None | none | Python 2.7 or 3; Revit 2022 for link adapter | offline | reviewed |
| [element-identity](core/element-identity.md) | python | Read identity and match a type | Unique match or ambiguity | read-only | None | clr-property-access | Revit 2022 / Dynamo 2.12 / IronPython 2.7; Python 3 CLR requires separate verification | offline | reviewed |
| [joint-check](core/joint-check.md) | csharp | Compare a port with its expected state and check joint geometry | Named differences, empty on agreement | read-only | None | port-snapshot | Revit 2022.1 / C# | runtime | reviewed |
| [parameter-access](core/parameter-access.md) | python | Resolve and convert typed values | Read, plan or checked write | document-write | Caller for writes | none | Revit 2022 / Dynamo 2.12 / IronPython 2.7; Python 3 with compatible Revit host | offline | reviewed |
| [physical-connectors](core/physical-connectors.md) | python | Extract HVAC contacts and join passages | Port graph and pair changes | read-only | None | none | Revit 2022 / Dynamo 2.12 / IronPython 2.7; Python 3 with compatible Revit host | offline | reviewed |
| [physical-hvac](core/physical-hvac.md) | csharp | Resolve HVAC ports and peers | Live physical connectors | read-only | None | none | Revit 2022.1 / rvt-mcp / C# | runtime | reviewed |
| [port-snapshot](core/port-snapshot.md) | csharp | Capture a physical HVAC port before regeneration | Detached coordinates, section, system, peers and read errors | read-only | None | physical-hvac | Revit 2022.1 / C# | runtime | reviewed |
| [table-payload](core/table-payload.md) | python | Check table headers and shape | Named columns and rows | read-only | None | none | Python 2.7 or 3 | offline | reviewed |
| [transaction-receipt](core/transaction-receipt.md) | python | Track native write and failures | Status and cleanup receipt | document-write | Owns native transaction | none | Revit 2022 / Dynamo 2.12 / IronPython 2.7; Python 3 with compatible Revit host | offline | reviewed |

## mep

| Block | Language | Purpose | Result | Mutation | Transaction | Dependencies | Runtime | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [connector-size-signature](mep/connector-size-signature.md) | python | Group measured sections | Sizes in mm and rejects | read-only | None | none | Revit 2022 / Dynamo 2.12 / IronPython 2.7; pure helpers Python 2.7 or 3 | offline | reviewed |
| [fitting-check](mep/fitting-check.md) | csharp | Verify a fitting independently of the outer duct ends | Type, port pairing and section differences | read-only | None | joint-check | Revit 2022.1 / C# | runtime | reviewed |
| [host-cover-map](mep/host-cover-map.md) | python | Map actual insulation and lining | Host and cover IDs, scope | read-only | None | none | Revit 2022 / Dynamo 2.12 / IronPython 2.7; pure helpers Python 2.7 or 3 | offline | reviewed |
| [insulation-workset](mep/insulation-workset.md) | python | Correct dependent worksets | Plan, staged change and verification | document-write | Caller, verify after commit | none | Revit 2022 / Dynamo / IronPython 2.7; Python 3 with compatible Revit host | offline | reviewed |
| [nested-hierarchy](mep/nested-hierarchy.md) | python | Trace nested families | Bounded hierarchy with conflicts | read-only | None | none | Revit 2022 / Dynamo 2.12 / IronPython 2.7; pure helpers Python 2.7 or 3 | offline | reviewed |
| [positional-resolution](mep/positional-resolution.md) | python | Match compatible candidates | Unique or unresolved assignment | read-only | None | none | Python 2.7 or 3; Revit record extraction caller-owned | offline | reviewed |
| [reference-level](mep/reference-level.md) | python | Change reference level at fixed Z | Level plan and checked edit | document-write | Caller, local subtransaction | none | Revit 2022 / Dynamo 2.12 / IronPython 2.7; pure helpers Python 2.7 or 3 | offline | reviewed |
| [takeoff-geometry](mep/takeoff-geometry.md) | csharp | Locate a perpendicular approach and check the actual takeoff | Station on the host axis and measured attachment errors | read-only | None | physical-hvac | Revit 2022.1 / C# | runtime | reviewed |
| [terminal-attachment](mep/terminal-attachment.md) | csharp | Inspect or restore a terminal’s direct physical attachment | Host peer or verified End to Curve connection | document-write | Caller for attachment | physical-hvac | Revit 2022.1 / C# | runtime | reviewed |

## views

| Block | Language | Purpose | Result | Mutation | Transaction | Dependencies | Runtime | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [annotation-state](views/annotation-state.md) | csharp | Detect lost tags, shifted heads and changed dimension references | Read-only baseline and annotation differences | read-only | None | none | Revit 2022.1 / C# | runtime | reviewed |
| [graphic-overrides](views/graphic-overrides.md) | python | Preserve unrelated graphics | Prepared foreground settings | read-only | Caller applies settings | none | Revit 2022 API context; Python 2.7 or 3 syntax | offline | reviewed |
| [stable-reference-preflight](views/stable-reference-preflight.md) | python | Check reference ownership | Resolution and suitability | read-only | None | none | Revit 2022 API context; Python 2.7 or 3 syntax | offline | reviewed |
| [view-domain](views/view-domain.md) | python | Classify a view point | Inside, outside or boundary | read-only | None | none | Python 2.7 or 3; caller supplies view-local coordinates | offline | reviewed |
