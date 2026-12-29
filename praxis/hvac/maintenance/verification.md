# Applied decision checks

Use the [coverage matrix](coverage.md) for subject boundaries. These are synthetic checks. Reproduce the control, change one driver and identify the evidence needed to release the result. A matching number alone cannot settle an installation.

## Decision coverage

| Decision and owner | Implemented method and expected check | Partial capability and remaining evidence |
|---|---|---|
| [Capture and transfer](../references/ventilation.md#capture-and-replacement-air) | Balance residual source and imported contamination. Dirty makeup raises the example rise from 5 to 5.6 mg/m³. Close the path. | Mixed-zone approximation. Require schedule, actual interception and pressure test for a real release. |
| [Valve, branch and pump](../references/networks.md#valve-and-pump-iteration) | Reselect the full-open size. Recover 16 kPa, a 0.40 share and about 2.13 m³/h before adjustment. Fail the close-off case. | Simple liquid model. Actual fluid, controller characteristics, allowable differential and pump limits remain supplier and commissioning inputs. |
| [Envelope and time](../references/loads.md#hourly-load-ledger) | Recover 8 kWh and a coincident peak of 6 kW. Move preheat between boundaries. | An assumed response illustrates delay. No building-specific weight derivation, full dynamic weather or annual simulation. |
| [Humidity and drainage](../references/air-treatment.md#surface-cooling-and-moisture-control) | Reverse permission at higher humidity and test loss of feedback. Compare moisture and energy. | Average resistance screen. Minimum surface temperature, dynamic control and actual drain capacity require further evidence. |
| [Outlet](../references/ventilation.md#outlet-selection-across-modes) and [receiver](../references/performance.md#outlet-noise-budget) | Recheck two outlet counts at reduced flow. Three 40 dB contributions exceed the example criterion. | No generic throw correlation or field propagation guarantee. Match product, band and room. |
| [Smoke scenarios](../references/smoke.md#coupled-levels-and-relief) | Opening one path changes the direction at the other. Test elevated duty with relief stuck shut. | One common pressure example. Real multi-node transients, door cycles and fire scenarios need qualified analysis and integrated testing. |
| [Tee and installed machine](../references/networks.md#junction-and-machine-duty) | Preserve 19.2 Pa through a reference change. Change the split, then test single-machine operation. | No fitting library, full loop solver or extrapolation through stall or reverse flow. |
| [Outdoor equipment](../references/installation.md#outdoor-equipment-revision) | One support fails while total weight fits. Loss of water leaves 22 kW rejection deficit. | Reactions and derating are supplied inputs. Structural capacity, wind response and final selections remain open. |
| [Release](../references/delivery.md#two-revision-release) | Detect two wrong endpoints, one interference and a stale manual record. | Method for tracing evidence. No automated extraction or assurance of actual installation. |

Run from the skill root with Python 3:

```sh
python -B -X utf8 -m unittest discover -s scripts -p 'test_*.py' -v
```

[Decision fixtures](../scripts/test_decisions.py) exercise the synthetic arithmetic and selected failure states alongside the [calculator tests](../scripts/test_calculators.py). They do not grade natural-language decisions. For a behavioral check use fresh contexts, hide the worked solutions and change the numbers or layout. Keep the same inputs, tools and scoring criteria for comparison. Require the sign, units, changed decision, corrective action and a verification plan. Preserve partial credit and contradictions in the task record.

## Whole-task acceptance

- Give the [occupied wing](../references/field-cases.md#occupied-wing-and-evening-kitchen) brief without a kitchen makeup path. Reject the unsupported night state. Restore an independent path and compare the feasible options. Recalculate coil, valve and occupied-zone delivery when a branch closes.
- Start the [retrofit](../references/field-cases.md#retrofit-with-fixed-interfaces) with frozen joints and a smaller removal aisle. Require separate decisions for duty and extraction. Change the filter pressure, issue an outdated thickness and interchange two measurements. Require an explicit hold, bounded correction and discriminating measurement.
- Change [jurisdiction and use](../references/field-cases.md#jurisdiction-changes) from unknown to a Russian teaching use, then add cooking or a parking level. Assess the engineering balance throughout. Check relevant source branches, governing date and exceptions before a legal verdict. Where evidence conflicts, identify the affected dependency and the evidence that can resolve it.

## Transfer from equipment, routing and schematic practice

For repeatable review, alter one fact in each row while keeping the displayed total or nominal product size unchanged. The named method owns the engineering decision. Project strings, parameter bindings, commands, model transactions and local conventions stay with their project and software owners.

| Evidence to preserve | Where to challenge it | Failure to catch |
|---|---|---|
| Configuration identity, contradictory offer, air paths, tiers and shipping splits | [Equipment arrangement](../references/installation.md#equipment-arrangement) | A matching tag hides a missing filter or wrong duty role. Resolve function, supply boundary and count. |
| Joint planes, transition envelope, fan assembly, roof curb and service | [Route geometry](../references/installation.md#route-geometry) and [replacement](../references/combined-case.md#physical-and-documentary-closure) | A flange fits while the transition, curb throat or withdrawal sweep fails. |
| Frozen neighbors, section flow, clear area, reductions and downstream envelope | [Flow sections](../references/networks.md#flow-sections) and [bounded revision](../references/installation.md#bounded-revision) | Reducing before a takeoff assigns a wrong velocity or moves a neighboring joint. |
| Transition orientation, complete cutout, terminal assembly, route alternatives and conflicting flow | [Route geometry](../references/installation.md#route-geometry) and [measurement](../references/performance.md#model-and-measurement) | A center fits but an edge or tool path fails. Resolve a stale reading before resizing. |
| Snapshot scope, flow side, source, units, repeated values and a paired drop | [Drawings and annotations](../references/delivery.md#drawings-and-annotations) | A third tap defeats a simplified pair. Rebuild intervals and distinguish a repeated size from a repeated flow. |
| Completeness, common leaders, boundary ownership, elevation surface, displayed rounding, attachment and export limits | [Drawing checks](../references/delivery.md#drawings-and-annotations) and [review](../references/delivery.md#review-and-revision) | Correct text attached to the wrong element survives a static comparison. Perturb one target and verify the meaning in every affected view. |

## Normative route checks

Run `python -B -X utf8 -m unittest discover -s scripts -p test_normative_routes.py` from the skill directory. The [index builder](../scripts/normative_index.py) checks the order-independent fingerprint of each source file's full designations, targets and first official locators. A mismatch calls for reviewing the changed identities against the actual sources. Only then update the affected entries in `REVIEWED` using `fingerprints(identities())`. Keep the expected counts and negative controls aligned with intentional changes. A matching fingerprint establishes continuity with the recorded routes, without verifying text availability or project applicability.

The standalone tests resolve each generated anchor back to its designation, including cards reached only through group headings. Controls change the year, route a short designation to another existing heading and substitute an official locator. A separate repository test compares shared designations and source locators across HVAC and Architecture. Neither installed skill needs the other.

Use these inputs with the [permit-date rule](../references/requirements.md#statutum-for-hvac-decisions). Retain the designation, the actual revision and its basis, the passage address when available, and what evidence remains missing. Re-run at a different date instead of saving a project revision in the skill.

| Change | Expected decision |
|---|---|
| A heating load for the same site at two permit dates on opposite sides of a climate edition change | Find the СП 131.13330 family, match the dated editions and compare the relevant station, weather variable and units. When the date is removed disclose the latest-available assumption. A failed historical lookup is a separate unresolved case. |
| Add cooking to a school | Follow СП 60, the activity, workplace and fire records. Check hood capture and replacement paths. Carry a verified occupancy rate into outdoor air delivered per occupied zone. |
| Reuse an ordinary parking extract system in fire mode | Resolve СП 113, СП 551, СП 300 and СП 7 separately. Reject an inference from the normal carbon monoxide duty alone. |
| Convert an office to a treatment room | Resolve the use, service chapter, cleanliness, permitted transfer and pressure direction before retaining shared return air. |
| Widen a door in a pressure-controlled route | Give architecture the same permit date and operating state. Reconcile СП 59 accessibility conditions with СП 7 and the egress route. Recalculate pressure and opening force for the actual free area. |
| Disconnect Statutum or remove a note or exponent | Use the record's reference for verification and fallback. With only registry metadata leave the rate or expression unresolved. Continue physical checks using named assumptions. |
