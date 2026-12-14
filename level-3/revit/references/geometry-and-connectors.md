# Geometry and connectors

## Frames

State document and frame for every point/vector: link-local, host, view, paper or raster. Supply origin/axes. Point transforms include translation; vector transforms do not. Resolve the actual link-instance transform; unloaded/failed transform is an error, not identity.

[coordinate-frames](../assets/blocks/core/coordinate-frames.md) projects coordinates and all eight BoundingBoxXYZ corners. Transforming only Min/Max fails for rotations. A projected bbox is an approximation, not proof of visibility, solid intersection or text collision.

Specify model/paper tolerance and scale at conversion boundaries. Crop loops, room boundaries and view range are distinct constraints. [view-domain](../assets/blocks/views/view-domain.md) uses declared loops; do not infer an outer loop from incidental order.

## Clash checks

Use a common frame and apply the instance transform for each linked model. Use bounding boxes to find candidates. Confirm the requested intersection or clearance against the relevant geometry and tolerance.

Identify the role of each volume from the family, parameters and project rules. An equipment family can include a body, insulation or a service clearance. Report physical clashes and clearance infringements separately, retaining the element and link identities. Report unknown roles and failed geometry checks as unresolved.

## Topology

Use MEPCurve.ConnectorManager or MEPModel.ConnectorManager. Filter domain and supported physical types. AllRefs can include logical/system references; confirm physical connectivity and exclude self/system edges.

[physical-connectors](../assets/blocks/core/physical-connectors.md) yields physical edges; [bounded-graph](../assets/blocks/core/bounded-graph.md) traverses an immutable snapshot. Report seed/parent/distance, boundaries, cycles, caps and shared ownership rather than scanning the entire model.

Reacquire connectors after movement/creation/regeneration/replacement. Persist snapshot records and owner identity; live connector handles are not durable cross-run identity. Distance/size matches are candidates, not proof of connection.

### Network coverage

For each root, compare expected terminals with those reached through physical edges. Key terminals by document, link instance where applicable and element identity. Check native system membership separately. A matching system label alone cannot establish a path.

Count each terminal once in the overall total and retain all reaching roots. Flag unexpected terminals, shared paths and system mismatches separately. If a cap, missing input or boundary prevents a decision, report the affected paths as unverified. Only a complete search within the agreed scope can establish that no path exists.

## Matching

Canonicalize [size signatures](../assets/blocks/mep/connector-size-signature.md) with explicit units/tolerance, preserving shape and unsupported cases.

[positional-resolution](../assets/blocks/mep/positional-resolution.md) requires identity/system/size filters and uniqueness/reservation. Distance does not implement solid overlap or validate fitting orientation; specify additional predicates where required.

Use actual relationships and provenance for [host covers](../assets/blocks/mep/host-cover-map.md) and [nested hierarchy](../assets/blocks/mep/nested-hierarchy.md). A parameter naming a host is reference data, not a physical cover relationship.

## Size groups for connector-based operations

For size-dependent type assignment or resizing, build transaction batches from actual physical connector geometry. Include domain, profile shape and dimensions in declared units and tolerance. Read rectangular width and height in the connector's local axes and preserve their order. For round profiles use diameter derived from `2 * Radius`. Resolve other profiles through their supported API contract. Missing or unsupported dimensions remain explicit unresolved inputs.

For transitions, branches and equipment with multiple ports, include all significant ports and their roles in the signature. Establish port correspondence from topology or a verified family mapping. Preserve ordered rectangular dimensions when matching rotated connections through their coordinate frames. Equal dimensions at one port alone do not establish compatibility of complete elements.

Within each size group, separate incompatible categories, families, target types and operation requirements. Apply the [workload limits](mcp-operations.md#batch-sizing-and-recovery) to produce bounded calls while keeping connected-node edits atomic. Grouping selects elements through the API and does not require changing the UI selection.

Resolve driving family parameters through the actual family bindings and project configuration. The generic workflow uses connector geometry without prescribing user-defined parameter names. Verify resulting geometry after regeneration when writing a driving parameter or assigning a type.

## Continuous duct runs

Minimize fragmentation while modeling. Before creating ducts, combine consecutive compatible spans into the longest straight runs the design allows. Check forward progress and alignment against the full 3D axis within tolerance. Treat intermediate waypoints and takeoff locations as planning coordinates. They do not by themselves require a joint. Create one duct between the outer endpoints wherever possible and place side takeoffs on that duct. When routing incrementally, extend a compatible free end within scope instead of adding another segment.

Keep a joint where the design or model requires one, including bends, inline fittings, changes in section, slope or rectangular orientation, and intentional fabrication or reporting boundaries. Check duct type, system, level, workset, phase, design option, insulation, lining and project fields for compatibility. Preserve unresolved boundaries.

If a redundant joint remains in scope, require the same alignment and compatibility checks plus a direct physical `End`–`End` connection with coincident endpoints within tolerance. Choose the retained duct by authoritative values and dependencies such as dimensions, tags and hosted branches. Plan any transfers before removing a span. Leave the joint intact if required data or references cannot be preserved.

Keep each coupled change within the [edit boundaries](#edit-boundaries). After commit, check the actual segment count, outer joints, branch positions and connections, insulation, lining, annotation references and placement. Resolve remaining unintended splits within scope or report what prevents consolidation.

## Edit boundaries

Before modifying a connected segment, capture both sides of each boundary joint with owner/connector IDs, position, orientation, section and system membership. Include both ends and the distant node of a transition. Assess dependent tags, dimensions and insulation when replacing elements. Identify the segment through continuous physical connections; system names and matching sections help find candidates. Check native connector-system membership separately from project labels. Takeoffs can involve physical `ConnectorType.Curve` connections.

Check available straight length and adjacent geometry. Regeneration can reverse a short segment or replace a fitting. Keep disconnection, insertion/replacement and reconnection of a coupled node in one rollback-capable transaction boundary. Reacquire elements/connectors and verify exact pairs, sections, systems, allowed movement, distant points and branch continuity. Roll back when the result violates planned boundaries.

When resizing a connected tee or takeoff, read each relevant port after the native commit. A connected duct can drive a tee port back to its original size. If that happens, test the intended connected duct and the controlling fitting parameter together. For a side takeoff, distinguish its branch opening from the host duct's full section.

If regeneration replaces a fitting, match it by role and physical neighbors on both sides. Confirm the appropriate port dimensions and branch flow. Verify insulation on the replacement by host, type and thickness and check the project fields needed for the deliverable. New fitting and insulation IDs can be valid; an absent cover or an open physical port is a different outcome.

For joints with fixed endpoints, record both positions, orientation and gap before editing. Compare against this baseline within the declared tolerances. Preserve any existing gap unless correction is in scope. Never widen a tolerance just to pass verification. A change requires a justified criterion, a revised plan and a fresh check.

For a takeoff, the duct’s `ConnectorType.Curve` origin can shift as the duct length changes while the fitting stays in place. Verify the fitting’s own port positions, orientation, attachment side and physical connections to both duct and branch after regeneration. Reject unintended fitting movement, a side change or a broken connection.

For `The Tap must be attached to duct`, resolve the element ID in the warning. An existing takeoff elsewhere on the riser may be affected. Physical connections can survive a geometric attachment error. Inspect the approach axis and placement on the round riser. Expand the repair only within the task's authorized scope, including far joints, insulation and dependents. During a rollback probe compare `DocumentChanged` deletions with the initial inventory.

Select [physical-hvac](../assets/blocks/core/physical-hvac.md) for the C# connector helper, [rectangular-elbow-run](../assets/blocks/mep/rectangular-elbow-run.md) for a checked elbow, [retarget-rectangular-accessory](../assets/blocks/mep/retarget-rectangular-accessory.md) for an existing accessory, or [rectangular-takeoff-to-round-riser](../assets/blocks/mep/rectangular-takeoff-to-round-riser.md) for that bounded takeoff operation. Read each block's profile and coverage before composing it.

## Direct air terminals on round ducts

Check the family host and the physical MEP attachment independently. An unhosted air terminal can have an `End` connected directly to a duct's `Curve`. Revit can report `The Air Terminals must be attached to duct` while that pair is still present. In Revit 2022.1 the hard `ConnectorFailures.FittingMustBeOnDuct` includes a deletion resolution. `FittingMustBeOnDuctWarn` can produce the same text as a warning. Record severity, failing IDs and available resolutions.

In one Revit 2022.1 batch failure, the seven failing terminals were on separate risers with one terminal per riser. Each still had its original `Curve` connection. Axial quarter-turns and reconnection restored direct width and cut-depth edits on all seven while preserving positions, flows and annotations. A repeated batch width probe committed without errors before its values were rolled back.

1. Reproduce the failing edit on one representative node with rollback. Use the original failure's IDs to inspect both split runs and single straight risers. A check of merged spans covers only those spans.
2. Record the duct centerline, section and both end joints, including the farther connection of any adjacent fitting. Record the terminals' positions, connector orientations, sizes, systems, flows and dependent annotations. For a merge, require a coincident physical `End`-to-`End` joint on the same axis and preserve the duct that carries the authoritative metadata.
3. Disconnect the affected direct terminals. If their families have a writable instance setting for the cut geometry, temporarily turn it off. Update the duct and restore the end joints. Reconnect all terminals with `MechanicalUtils.ConnectAirTerminalOnDuct` before restoring the cut settings. Revit projects the terminal onto the duct axis and selects an attachment face, so verify the original side, insertion point and orientation after regeneration.
4. If a trial edit still fails on a round duct, test a 90° rotation of the duct about its own axis, followed by reconnection. The duct centerline and both boundary joints must stay in place, and the grille must keep its previous orientation. This is a targeted repair to test for the failing configuration. It also applies to a single terminal on a standalone riser, with the same duct retained and no span removed.
5. Repeat an edit that previously failed, such as changing the instance width or cut depth. Check the native commit, failure messages and physical connections, then roll back the trial parameter values and read back the originals. If a warning persists, record whether the original joint and annotations survived and whether the edit can be made by disconnecting and reconnecting. A matching same-text warning and a hard deletion error have different outcomes.

The [round-duct-air-terminals](../assets/blocks/mep/round-duct-air-terminals.md) block performs the bounded reattachment, optional merge and optional axial rotation. Independently verify the committed model before expanding to more nodes. [Revit 2022 API](https://www.revitapidocs.com/2022/809187c2-49fe-38b1-59ee-9adf2a9765e4.htm)
