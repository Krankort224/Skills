# Engineering records, review and handover

Select the content needed for the recipient and project stage. Use the existing project format and [applicable requirements](evidence.md#select-requirements). The tests below concern engineering meaning. A concept reservation, coordinated design, installation detail and verified operating record support different decisions.

- [Calculation record](#calculation-record) for a reproduced duty or technical explanation.
- [Drawings and annotations](#drawings-and-annotations) for plans, sections, diagrams and references.
- [Schedules and specifications](#schedules-and-specifications) for equipment, materials and supply boundaries.
- [Interface assignments](#interface-assignments) for interdisciplinary decisions.
- [Review and revision](#review-and-revision) for consistency, completeness and change propagation.
- [Commissioning and handover](#commissioning-and-handover) for measured performance and operational use.

## Calculation record

Identify the question, served objects, reference revision, system boundary, mode, criterion and source. Keep design values, selected product data, predictions, measured results and drawing labels as separately identifiable values. Include the location, physical quantity, units, scale, state or reference basis and uncertainty wherever an alternative interpretation could change the result.

Show the governing equation or selection curve, assumptions, intermediate values, limiting case and an independent check. Explain how simultaneous duties were combined and where allowances were applied. For a network, give the path and section references, terminal requirements, device settings, total and available pressure at matching planes and the resulting operating point. For a coil, give both streams and identify any phase change. Make the check repeatable with unrounded inputs. State what failed, which option was chosen, its consequences and what evidence remains outstanding.

**A number with three meanings.** An air terminal can have a specified demand, a calculated allocation and a measured flow. A separate display field can be empty despite all three. Check column headings, parameter source, units, mode and revision. Preserve the distinction between a missing field, unset value, unsupported representation and numerical zero. Verify that a nonzero value has not disappeared through rounding. A reported zero upstream of connected demands requires a [network check](networks.md#flow-sections) and a check of the calculation state before changing any label.

## Drawings and annotations

| Representation | Information needed to resolve a decision | Check against |
| --- | --- | --- |
| Plan | Service and zone identifiers, equipment orientation, sizes, flow direction, axes or offsets, levels, access and continuation references | Room duties, actual route and floor-specific constraints |
| Section or detail | Datum, controlling surfaces, joints, structure, insulation, supports, installation and removal envelopes | [Critical clearances](installation.md#route-geometry), supplier boundaries and accepted openings |
| Air or water diagram | Sources and sinks, branches, circuits, bypasses, connected ports, valves or dampers, design flows, control and measuring points | Calculation paths, sequence and operating states |
| Control diagram | Sensor location, commanded device, feedback, enable, interlocks, limits, failure response and mode priorities | [Operating strategy](performance.md), power assignments and functional tests |

**Test the export boundary.** Identify the actual document state, included systems and categories, linked models, view direction, scale, crop and sheet placement. Compare object and type data, port geometry, connections, label targets and placements separately. An end-port list may omit a mid-run tap. A connection pair may retain a neighbor outside the selection. External pairs alone prove neither a passage through a multiport device nor visibility of the labeled edge. A bounding-box midpoint is only a candidate anchor. Resolve missing properties and neighbors at the original geometry and actual view. Repeat the export and visual check after editing.

**Assign flow and size to an interval.** Traverse the [physical branches](networks.md#flow-sections). For a straight run from A to B, locate a tap P by `t = ((P − A) · (B − A)) / |B − A|²`, requiring distinct endpoints and a fraction within 0 to 1 to the agreed tolerance. Check its offset from the axis, orientation and actual connection. Use true station along a curve. Split at all real takeoffs, including connections within a single model element. Show the common flow on its own side and identify every changed section with its installed orientation. At unchanged size, omit repeated flows only under an agreed convention that leaves branch quantities recoverable. Independent runs with equal values still need clear identification.

**Two terminals on one drop.** A near terminal takes 55 L/s from a run also serving a lower terminal at 25 L/s. A leader for 80 L/s belongs on the common interval. A label pointing beyond the tap suggests that 80 reaches the lower terminal. Correct the target and, if the schedule and drawing convention make the remainder unambiguous, the separate 25 may be omitted on the connecting interval. Keep any new size visible. A further takeoff invalidates this simplified reading. Verify the actual branch and local finished floor before applying a special low-level terminal convention.

**Select elevation evidence.** Identify whether the reader needs center, invert, outside bottom or clear underside of insulation. State the project datum and surface convention. Follow center changes along each physical run. One center elevation can describe a continuous axis through a shape change, while the underside may need a separate clearance dimension. For example, a horizontal 300 mm deep duct on a 3200 mm axis has a metal bottom at 3050 and a 40 mm insulated underside at 3010. A new 400 mm deep section at the same center lowers the underside to 2960. A 3000 mm clear limit now fails although the axis label is still true. Reopen [route geometry](installation.md#route-geometry).

Use the visible near edge of the actual component for an edge reference. A connector or neighboring flexible branch can have a different bottom from the terminal body. Verify displayed base, units, rounding, sign, prefix and any overridden text. Check clearance using original dimensions. With nearest-5-mm rounding two independent terminals at 3101 and 3102 mm both read 3100. They retain separate references.

**Check leaders and boundaries.** Compare the actual referenced object with the apparent graphical endpoint. A neighboring duct with the same current value can conceal a wrong attachment until a later revision. Group identical marks only with individually traceable targets and compatible functions. Distinguish duty and standby service. Inspect text, leader landings, line crossings, adjacent views, frame and clipping at issue scale on both the view and sheet.

For work handed to another party, reference the verified handoff node. For a continuation on another sheet check the matching view and system. Across model boundaries transform both endpoints to one frame and compare position, orientation, size, service and actual receiving package. A shared size or nearby line is insufficient. Separate fixed label text from element notes and package identifiers. Check other views before replacing a shared field.

## Schedules and specifications

Reconcile equipment by physical instance, service, level, role, mode and revision. Preserve original identifiers. Normalize spelling or alphabet variants only for search. Resolve collisions by connections, function and location before counting. Check both streams of a combined unit and every accessory category. A service clearance or virtual calculation break is not a purchasable item.

- For a fan or pump, carry duty flow and fluid conditions, pressure convention and boundary, operating range, efficiency basis, speed, drive, electrical demand, control, sound and mounting requirements. Include the limiting clean and loaded cases where applicable.
- For an air handler, identify functional sequence, each air state and pressure allowance, heat recovery, filter condition, coil duties, fluid temperatures and flows, drainage and [assembly data](installation.md#equipment-arrangement). Distinguish casing dimensions, shipping pieces and service clearances.
- For distribution, list materials and service class, actual size convention, joints, supports, protective treatments, insulation and vapor control, terminal ranges, isolation and regulating devices. Tie each specified test and tolerance to an applicable requirement or agreed performance basis.
- Map each required component to quantity per assembly, number of assemblies, supply inclusion, installation responsibility and evidence. Reconcile supplementary components in both directions. A drive appearing in fan and panel descriptions could be one supplied device. Confirm scope before deleting a duplicate or creating a second order.

For substitutions, verify simultaneous performance at the design conditions, control and utility compatibility, maintenance, interfaces and equivalent evidence. Record conflicts between approved schedules and supplier selections as open decisions. An omitted accessory in one table or a larger nominal capacity alone cannot settle equivalence.

## Interface assignments

Give the recipient a locatable, answerable request. Identify the affected object and revision, location and datum, proposed duty or envelope, governing cases, allowed variation, requested response and owner. Record the returned condition, any change and where it was incorporated.

| Recipient | HVAC contribution | Response to verify |
| --- | --- | --- |
| Architecture and structure | Shaft continuity, access doors, openings, loads, support reactions, vibration isolation and replacement route | Available clear dimensions, structural provision and any limits on locations or penetrations |
| Electrical and controls | Operating and starting demand, supply characteristics, availability by mode, sensor and actuator list, alarms and feedback | Confirmed supply, protection and actual command and feedback paths |
| Plumbing and utilities | Coincident demand, pressure and temperature range, connection point, drain level and condensate duty | Available service, acceptance limits and gravity fall or alternative drainage |
| Fire and other specialist teams | Boundary crossings, shared equipment, scenario states and access | Applicable assembly and compatible requirements for each [scenario](smoke.md) |

If one discipline changes a level, recheck the physical path on both sides, including local drops and trap space. A response accepting a shaft area alone leaves [dimensional fit](installation.md#coordination-and-openings) unresolved. Distinguish proposed, accepted, incorporated and field-verified interfaces.

## Review and revision

Derive expected records from service functions. A chilled-water coil requires consistency across air and water representations. A standalone extract fan without a water circuit has no corresponding cooling-water connection to find. For each field identify the expected set and count consistent, conflicting, confirmed missing and unevaluable items separately. An empty expected set is inapplicable.

Before declaring an omission, establish the issue set, revisions, drawing extents, readable text, reference attachments, nested tables and actual insertions. Check the search method on a known item in the same representation. Compare a second representation when text extraction, spelling or clipping could explain a miss. Two appearances of one referenced object can still represent one physical unit.

**Coverage example.** Of 12 expected coil water flows, 9 match, one differs and two are on an unreadable attachment. Ten can be compared, one conflict is confirmed and two remain open. If the recovered attachment contains only one of the two, check its scope and remaining references before classifying the last as missing.

Locate every material finding on both sides, state expected and observed values, consequence, required decision and retest. Follow a [bounded revision](installation.md#bounded-revision) through changed branch demand, pressures, equipment selection, inputs to other trades, schedules, settings, quantities, labels and tests. Preserve unaffected decisions. If a component still connects but its performance or removal path fails, report the separate outcomes. Verify the delivered artifacts independently of a successful edit, export or calculation run.

## Commissioning and handover

Agree the applicable test method, tolerances, uncertainty treatment, reference instruments and required witnesses for the actual service. Follow the approved equipment and site procedures. Confirm installation, cleanliness, system readiness, sensor calibration and test access. Record static checks and [balancing](networks.md#balancing) separately from functional performance. See [ASHRAE, Testing, Adjusting, and Balancing](https://handbook.ashrae.org/handbooks/A19/SI/a19_ch39/a19_ch39_si.aspx) and [Air Handling and Distribution, building system commissioning](https://handbook.ashrae.org/Handbooks/S24/SI/S24_Ch04/S24_Ch04_si.aspx).

1. Pair each target with exact test location, boundary, mode, timestamp, actual conditions, device settings, measured value, units and measurement uncertainty. For a nonzero positive target report `(measured − target)/target`. At zero compare the absolute residual to the agreed leakage or shutoff criterion.
2. Reconcile main and terminal flows under the same conditions and check every critical endpoint. Two branches targeted at 500 m³/h each can measure 400 and 600 with a correct total. Errors of −20% and +20% fail an illustrative ±10% limit even allowing ±10 m³/h measurement uncertainty. A reading of 455 ± 10 overlaps the lower bound of 450. Under a rule requiring the whole interval inside tolerance, refine the measurement before accepting it. Restore the required split and repeat the main check.
3. For each required mode and transition trace stimulus, command, actual position or speed and delivered room or plant response. At low flow check outdoor delivery, humidity, pressure and stability. Verify permitted fallback and recovery against the approved sequence. Use specialist procedures for protective systems. Distinguish a displayed command from a confirmed physical response.
4. Hand over the verified configuration, record drawings, test results, setpoints, calibration and balancing records, operating limits, maintenance tasks, replacement instructions and training needs. Identify deferred seasonal tests and unresolved defects with responsible party, operational effect, conditions for retest and closure evidence. Report commissioned capability only for the states actually demonstrated.

## Two-revision release

Compare the approved baseline, the proposed installation and the evidence of what was actually built. Keep identifiers through splits and replacements or supply a one-to-many crosswalk by service, host, location, end planes and flow direction. A renamed item, an invisible branch or a new physical joint needs explicit reconciliation.

| Follow the change | Who must confirm | Reopen when |
|---|---|---|
| Room and terminal → section → common duty | HVAC designer and balancing engineer | Assignments, measured branch flow, control settings or measurement basis differ |
| Equipment port → physical joint → insulated envelope | Supplier, installer and HVAC designer | A connection moves, a service side changes or a support blocks removal |
| Envelope → penetration → rated boundary | Structural and fire specialists with the responsible designer | Clearance, edge distance, reinforcement or tested sealing system changes |
| Calculation → diagram → schedule → order | Discipline lead and package recipient | A manual value, procurement option, leader attachment or issue revision lags the change |
| Installed condition → functional test → record | Commissioning lead and operator | Control mode, sensor validity, terminal identification or defect disposition remains unclear |

**Worked change.** In revision A, endpoints East and West require 60 and 40 L/s in the occupied mode. A 400 mm bare duct with 25 mm insulation on both sides has a 450 mm envelope in a 480 mm clear opening. The 30 mm total remainder still needs a joint, installation tolerances, edge and firestop checks. In B, insulation rises to 50 mm on each side. Width is now 500 mm, a 20 mm interference before allowances. Stop the affected release even if centerlines match and the manual schedule still says 25.

Test a reroute, a coordinated new opening or a verified alternate insulation build-up. Recheck section losses, controls and access if length, fittings or free area change. Send the revised envelope and tolerance to structures, coordinate the sealing detail and obtain responses against the same revision. A local exemption from submitting a separate opening request cannot make the envelope fit. Update the manual thickness, affected quantities and drawing references even when the internal duty is unchanged.

A report of 40/60 L/s still totals 100. Resolve the two deviations of −20 and +20 L/s. Trace instrument IDs and actual terminals before touching the dampers. Repeat paired readings in one known mode and check the common flow independently. If references were exchanged, correct the mapping and reissue the report. If the readings persist at the verified terminals, check resistance, settings and pressure before rebalancing. Retest both and inspect [the other branches](networks.md#balancing). A command indication or completed checklist cannot establish delivery.

Record the cause, changed and preserved interfaces, rejected alternatives, corrections, owners, test conditions, raw and displayed values and remaining holds. End propagation only where the boundary conditions remain valid and supporting evidence belongs to the current revision. Reopen the decision when new evidence changes an assumption.
