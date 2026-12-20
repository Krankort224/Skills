# MEP installation and joints

## Size groups for connector-based operations

Group size-dependent type assignments or fitting and duct edits by actual physical geometry. Include domain, shape, significant ports and their roles. Use the connector's local axes for ordered rectangular width and height and use `2 * Radius` for round diameter. Declare units and tolerance and leave unavailable or unsupported sections unresolved. Use [connector-size-signature](../assets/blocks/mep/connector-size-signature.md) to canonicalize supported sections.

Establish port correspondence through physical topology or a verified family mapping. Check ordered dimensions and orientation in the actual connector frames, including at transitions and rotated rectangular connections. Subdivide incompatible categories, families, target types and operations. Use [measured invocation limits](mcp-operations.md#batch-sizing-and-recovery) while keeping connected edits atomic. Sorting element IDs by API data can leave the UI selection alone.

Resolve driving parameters through the actual family bindings. After writing a driving value or changing a type, regenerate and verify actual connector geometry. A connected duct can drive a fitting port back to its previous size. Check the intended connected duct and fitting parameter together when they constrain one another. Assess a takeoff branch opening against its own section.

## Continuous duct runs

Create the longest straight compatible spans the design allows. Check alignment and forward progress on the full 3D axis. Waypoints and takeoff stations can stay within a single duct between its outer endpoints. In an incremental route, extend a compatible free end in scope where possible.

Keep joints required by bends, inline fittings, changes in section, slope or rectangular orientation, fabrication or reporting. Check duct type, system, level, workset, phase, design option, insulation, lining and project fields for compatibility.

Consolidation requires compatible collinear spans at a direct physical `End` to `End` joint with coincident endpoints within tolerance. Choose the retained element by its authoritative values and dependencies. Resolve transfers of hosted branches, covers, parameters and annotations before deleting a span. Preserve unresolved joints. After commit, verify segment count, outer joints, branch attachment and [dependent state](dependency-transfer.md#dependent-state).

## Fitting installation

Where the typed tool suffices, select the required elbow, tee, union, transition or cross using current connector IDs. A side tap on an uninterrupted host requires its own attachment method. Check the selected fitting kind, routing preferences and types against the intended profiles, orientation and connection angle or approach. Verify connector availability, system compatibility and editability, including any group or pin constraints. For each incident segment, record its directed axis, outside endpoint, fitting-side endpoint and allowed trim or extension. Check available straight length against native short-curve limits and any design or manufacturer minimum. A representative [authorized rollback trial](transactions.md#preview-and-rollback-probes) can establish actual take-up when the routing rule or variant gives insufficient evidence.

When two fittings share a straight span, subtract both signed take-ups from the available axial length. Check the remaining length and the clear opening for any branch against the actual fitting bodies and flanges. Revit’s short-curve tolerance alone cannot establish installation clearance.

Regenerate and reacquire the resulting fitting and incident segments. Verify fitting kind, actual section and the intended physical connector pair at each interface. [fitting-check](../assets/blocks/mep/fitting-check.md) checks kind, symbol, adjacent ports and sections within its contract.

Evaluate the resulting fitting-side endpoint on each original axis separately. Use its signed station along the planned direction, transverse offset and change in length to detect excessive trim or extension. Check end order, direction and remaining straight length. For an elbow or transition, examine both ends even if only one was expected to move. Verify the [outside ports](#external-joints) separately.

## External joints

Capture every outside port of the edited node independently of the fitting. Include both sides of each boundary pair, their owner and connector identities, positions, orientations, sections and system membership. Record a free port explicitly. On a transition, include the distant end and its adjacent joint. Capture gap and direction at fixed joints before editing and use task-approved movement and gap tolerances per port.

When temporary disconnection is required, recheck the recorded pair and disconnect just those two ports. After the edit, resolve both endpoints again. Verify the intended section, alignment and availability before reconnecting. For a native direct join, check the exact pair even when a tool reports an existing connection through a fitting. A branch joining an existing network may intentionally acquire the host system ID. Specify that result explicitly and verify the original system on rollback.

After native regeneration, compare outside ports and their exact peers with the baseline or intended substitution. Verify positions, orientations, sections, gap, system state and free ends independently of whether the inserted or replaced fitting passed its own checks. Preserve an existing gap when its correction is outside scope. A tolerance change requires a justified criterion, revised plan and fresh verification. [joint-check](../assets/blocks/core/joint-check.md) covers explicit pair comparisons under its contract.

Keep disconnect, edit, reconnect, dependency changes and verification for the coupled node inside an appropriate [rollback-capable boundary](transactions.md). Regeneration can reverse a short segment or replace a fitting. When replacement is allowed, identify the fitting by its role and physical peers and verify both sides, sections, branch flow and dependents. Compare approved flow values separately from calculated `Connector.Flow`.

## Takeoff alignment and attachment

Resolve the host centerline and local section at the intended station and the approach axis from the branch towards the host. Project in the model frame and check that the approach reaches the intended host surface or fitting attachment geometry within tolerance. Verify station limits, attachment side, approach direction, available straight length, and local section and orientation. On a round host, relate the fitting to the radius and radial direction at the station. On a rectangular host, use the intended face and its local axes. Use the fitting's actual ports on both sides for placement and orientation checks. [takeoff-geometry](../assets/blocks/mep/takeoff-geometry.md) supports bounded geometry checks.

For a straight radial approach, project the free branch port onto the host axis. The station must lie within the allowed host span, and the vector from the branch port toward that station must point forward along the branch connector with a small transverse error. An offset or oblique fitting needs its own approach and attachment criteria. When using `NewTakeoffFitting` with a branch connector and host curve, verify the resulting family and type against the routing and design requirements. If type assignment replaces the returned element, resolve the replacement before verification. Match rectangular port dimensions to the physical axes, accounting for width and height correspondence when the axes cross.

Read back the exact physical pairs to the host and to the branch, and check fitting position, orientation, attachment side and section after regeneration. A host duct's `ConnectorType.Curve` origin can shift when the duct length changes even if the fitting kept its placement. Use the `Curve` peer for pair evidence and the fitting ports for geometry evidence.

For `The Tap must be attached to duct`, resolve the failing IDs and check the indicated takeoff's placement and approach. A takeoff elsewhere on the same host may be implicated. Physical pairs can survive a geometric attachment error. Check far joints and dependents before any authorized repair. Compare the trial's `DocumentChanged` deletions with the original inventory when the failure policy may delete elements.

## Direct air terminals on round ducts

Check family hosting and MEP attachment independently. An unhosted terminal can have a physical `End` to duct `Curve` connection and still report `The Air Terminals must be attached to duct`. Capture failure IDs, severity and available resolutions. In Revit 2022.1 the hard `ConnectorFailures.FittingMustBeOnDuct` can offer deletion. `FittingMustBeOnDuctWarn` can use the same message with warning severity.

Use a rollback trial of the failing instance edit to identify the affected node. Inspect the failing IDs on both standalone and split runs. Record the duct axis, diameter, both end joints and the farther ports of adjacent fittings. Record the terminal insertion point, orientation, side, size, system, flow and annotation state.

For bounded reattachment, disconnect the affected direct terminals and temporarily disable a writable instance cut setting when the family provides one. Complete any authorized duct or end-joint change, then reattach with `MechanicalUtils.ConnectAirTerminalOnDuct` before restoring the cut setting. [terminal-attachment](../assets/blocks/mep/terminal-attachment.md) can inspect or reattach the exact physical terminal pair under its contract. Revit can project a terminal toward the duct axis and choose an attachment face. After regeneration verify the original side, insertion point and orientation as well as the pair. For dependent cuts, compare fitting types and positions with multiplicity. Check the retained marks, flow settings and annotation references. Verify actual roll against the planned transverse axis when rotating the host.

If reattachment leaves the original failure on a round duct, trial a quarter-turn of that duct about its own centerline followed by reconnection. Require the centerline and boundary joints to stay within tolerance and preserve terminal position and orientation. The same check applies on a standalone riser without a merge. Use [continuous run rules](#continuous-duct-runs) and [dependency transfer](dependency-transfer.md) if consolidation is independently needed.

Repeat an edit that had failed, such as width or cut depth. Check native commit and failures, original position, physical pair, flow and annotations. Roll back the trial values and reread the originals. Report any remaining warning or failed editability check with the observed severity and affected IDs. [Revit 2022 API](https://www.revitapidocs.com/2022/809187c2-49fe-38b1-59ee-9adf2a9765e4.htm)
