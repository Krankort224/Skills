---
name: hvac
description: Frame, develop, calculate, compare, coordinate, document, review or diagnose building heating, ventilation, air conditioning, heat and cooling supply, and smoke control decisions. Use for whole systems or bounded changes, including effects on indoor conditions, controls, space, energy and noise.
---

# HVAC

Start with the requested result. Select an operation and the affected [subject owners](references/index.md) independently. Reuse existing inputs and accepted decisions. Combine procedures when the result depends on more than one activity. For coupled changes see the [worked decisions](references/field-cases.md) and [verification cases](maintenance/verification.md).

Use the local methods for the decision at hand. Keep units, boundary, mode, revision and evidence attached to results that pass between methods. Identify missing inputs that could reverse a decision.

## Choose an operation

| Requested decision | Procedure | Observable result |
| --- | --- | --- |
| What must the system achieve? | [Task definition](operations/brief.md) | Design basis and open inputs by affected decision |
| How should the building be served? | [Concept](operations/concept.md) | Service strategy, system boundaries and feasibility checks |
| What duty, flow or performance follows? | [Analysis](operations/analysis.md) | Reproducible result with validity limits |
| How will a solution or revision work in detail? | [Development](operations/development.md) | Coordinated duties, components, paths and settings within scope |
| Which feasible option best meets the objectives? | [Comparison and optimization](operations/optimization.md) | Conditional ranking and trade-offs |
| Can the disciplines meet at this interface? | [Coordination](operations/coordination.md) | Reconciled interface or actionable conflict |
| How should the decision be communicated? | [Documentation](operations/documentation.md) | Requested deliverable checked against its basis |
| Does the evidence support the intended use? | [Review](operations/review.md) | Findings, consequences and verdict by claim |
| What explains a discrepancy? | [Diagnostics](operations/diagnostics.md) | Tested explanations, corrective action or distinguishing check |

## Shared design contract

1. **Define the service before the device.** Identify who or what is served, the required state, where and when it must hold, and the criterion and evidence for success. Separate physical feasibility, applicable obligations and fixed project constraints from preferences. If constraints conflict, show the conflict and identify which decision must change before ranking options.
2. **Draw the boundary for each governing condition.** Trace supply, return, transfer, discharge, source and sink as applicable. Mark what crosses the boundary and which quantities are imposed or solved. Match climate, occupancy, process loads, availability and control state in time. Check distinct governing cases such as peak demand, low load, startup, changeover or loss of service when they could change the decision. Combine coincident demands only on a justified basis.
3. **Make inputs comparable.** Keep source, revision, location, units, sign, reference state and time basis with consequential values. Distinguish specified, measured, assumed and calculated quantities. Convert to a common basis before comparing. Bound uncertain inputs and identify whether the range reverses a choice or crosses a limit. Leave that conclusion conditional if the range cannot be resolved.
4. **Account for the mechanism.** Balance mass and energy across the boundary, including storage, work and heat transfer where relevant. Account for sources and sinks when tracking individual constituents. Justify neglecting accumulation. Trace a residual to missing paths, definitions, measurements or model assumptions before adding capacity. A closed total can still mask a shortfall at one terminal.
5. **Test the coupled solution.** Match equipment output at actual entering conditions to demand and to the network operating point. Check how route geometry, available pressure, control response and installation constraints alter delivery. Trace the resulting state back to the served space and adjacent services. Reconcile feedback until the same conditions satisfy both sides or expose the limiting incompatibility.
6. **Challenge the result.** Check against a separate balance, limiting case, independent estimate or observation appropriate to the claim. Relate discrepancies to the decision tolerance and evidence quality. Identify the failed criterion, cause or remaining alternatives, smallest viable correction and checks to repeat. Distinguish predicted, installed, commissioned and observed performance.

## Whole systems and local changes

For a whole system, connect space requirements to zoning, terminals, distribution, plant, utilities and rejection or exhaust paths. Trace controls and physical access across that chain. Check operation through installation, commissioning, occupancy, maintenance and replacement to the extent each affects the requested design stage.

For a local change, record the baseline, proposed difference, fixed external interfaces and permitted scope. Follow each changed quantity or physical envelope into dependent decisions, including parallel branches and controls. Stop on a path when evidence shows its interface stays within the accepted range in relevant modes and dependent decisions remain valid. If a fixed interface fails, seek an in-scope alternative or identify the required upstream decision. Reconcile changed values in issued information even when they remain within tolerance. Preserve unaffected work and flag dependent items outside the edit scope.

Use [evidence and applicability](references/evidence.md) for authority, normative selection, method provenance and coverage. Return the requested result with its decisive assumptions, checks actually performed, unresolved consequences and evidence needed to settle them.

## Find a method

| Engineering question | Start here |
| --- | --- |
| Which conditions, loads and strategy govern? | [Demand and system choice](references/loads.md) |
| How do rooms receive air, heat and moisture control? | [Ventilation](references/ventilation.md), [air treatment](references/air-treatment.md) |
| Can emitters, sources, pumps and fans meet the same duty? | [Heating and cooling plant](references/plant.md), [networks](references/networks.md) |
| What changes at a connection or building interface? | [Installation and revision](references/installation.md) |
| How does the system behave in operation or emergency? | [Controls, energy and sound](references/performance.md), [smoke control](references/smoke.md) |
| What evidence must the recipient receive? | [Documentation, review and handover](references/delivery.md) |

For a normative question [establish jurisdiction and applicability](references/requirements.md). Use [Statutum MCP](references/requirements.md#statutum-for-hvac-decisions) first. Search by the designation on the selected card. For Russia, use the revision in force on the construction permit issue date (РНС), or the latest available if that date is unknown and disclose that choice. Resolve conflicting evidence and check the original when needed. For a confirmed Russian project select the [Russian catalog](references/normative/ru/index.md) by decision and verify the applicable provisions. Keep physical checks available when the legal basis remains open.

The [two-zone revision](references/combined-case.md) shows how one equipment change affects service, pressure, installation and acceptance. Use the [calculator guide](references/calculators.md) before running the Python 3 commands for moist air, hydronics, simultaneous loads or section losses. For applicability limits and exercised cases see [coverage](maintenance/coverage.md). The [source record](sources/index.md) supports maintenance and attribution.
