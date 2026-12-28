# HVAC subject map

Choose a linked owner for the engineering decision and an [operation](../SKILL.md#choose-an-operation) for the requested activity. Read the selected section with its prerequisites. Follow a dependency when it can change the result. For a known decision go directly to the method.

For cross-cutting questions use [system selection](loads.md#choose-the-service-arrangement), [coincident loads](loads.md#coincident-demand), [bounded revision](installation.md#bounded-revision), [drawing content](delivery.md#drawings-and-annotations), [commissioning](delivery.md#commissioning-and-handover) or [jurisdiction selection](requirements.md). For reproducible SI checks see [calculators](calculators.md). For [applied methods by decision](../maintenance/verification.md#decision-coverage) choose the row affected by the change. The [occupied wing and retrofit](field-cases.md) show how to combine them.

- [Demand and use](#demand-and-use) establishes the service.
- [Systems](#systems) assigns delivery and supply functions.
- [Shared methods](#shared-methods) connects physics, calculation and implementation.
- [Building interfaces](#building-interfaces) reconciles the system with other work and its lifecycle.

## Demand and use

| Owner | Decision | Consequence to follow |
| --- | --- | --- |
| [Building typologies](loads.md#use-and-availability) | Which uses, schedules, adjacencies, process exposures or continuity needs change ordinary service assumptions? | Apply the differences to the affected zones and operating modes. Verify special requirements separately. |
| [Indoor environmental conditions](loads.md#conditions-at-the-receptor) | Which temperature, moisture, air quality, air motion and pressure relationships must hold at which receptors and times? | Pass evaluation locations and criteria to service selection. Check occupied conditions after delivery and mixing. |
| [Building thermal performance](loads.md#zone-heat-balance) | How do climate, envelope, solar exposure, storage, infiltration and internal gains affect zone demand over time? | Transfer coincident sensible and moisture contributions with their boundaries. Reconcile outdoor air counted at the zone with treatment at the plant. |

## Systems

| Owner | Decision | Consequence to follow |
| --- | --- | --- |
| [Heating](plant.md#room-heating) | How is heat delivered and regulated across spaces, including perimeter and intermittent demands? | Match emitter duty and response to room conditions and available supply and return states. |
| [Heat supply](plant.md#source-and-standby) | How is heat produced, imported, recovered, stored and allocated across consumers? | Reconcile simultaneous duties, temperature levels, source limits and backup availability with the network. |
| [Ventilation](ventilation.md#outdoor-air-and-supply) | How do outdoor, supply, transfer, recirculated and exhaust air move through the building? | Trace contaminant paths, replacement air, pressure relationships and treatment loads across zone boundaries. |
| [Air conditioning](air-treatment.md#coil-selection) | Which air or local treatment process maintains the required sensible and moisture conditions? | Match entering and leaving states to ventilation, heating, cooling, condensate disposal and controls. |
| [Cooling supply](plant.md#cooling-and-rejection) | How are cooling production, distribution temperature levels, storage and heat rejection matched? | Check consumers, source energy, rejection conditions and effects on heat recovery at the same operating point. |
| [Smoke control](smoke.md#scenario-matrix) | Which spaces and paths participate in the established emergency scenarios? | Reconcile the fire strategy, compartment boundaries, pressure and flow paths, equipment availability and control priorities. Verify any shared components separately in each mode. |

## Shared methods

| Owner | Decision | Consequence to follow |
| --- | --- | --- |
| [Thermodynamics and heat and mass transfer](plant.md#hydronic-duty) | Which state changes, storage and transfer mechanisms govern the boundary? | Supply balances and constitutive assumptions to load, exchange and plant methods. |
| [Psychrometrics](air-treatment.md#moist-air-properties) | Which moist-air states and air mass basis describe mixing, heating, cooling and moisture exchange? | Transfer consistent state points, water balance and enthalpy differences to air treatment and equipment duties. |
| [Fluid mechanics](networks.md#pressure-loss) | Which hydraulic or aerodynamic pressure, flow and loss relationships apply to this medium and regime? | Supply local relations and validity limits to the network solution. |
| [Engineering calculations](performance.md#model-and-measurement) | How are states, balances, time steps, diversity, margins and uncertainties assembled and checked? | Own common calculation conventions. Keep each physical relation with its discipline and each system-specific load allocation with its system. |
| [Distribution networks](networks.md#flow-sections) | Which connected ducts, pipes, fittings and terminal paths carry the required flow? | Solve branch interaction, pressure budgets, balancing and insulation effects. Return the governing paths and available conditions to equipment and controls. |
| [Equipment](installation.md#equipment-arrangement) | Which component or assembly can deliver the required duty over the operating range? | Match performance data, connections, operating limits and auxiliaries to the network, utilities and service envelope. |
| [Controls](performance.md#control-sequences) | What is sensed and actuated, with which sequence, priorities, limits and response to transitions or faults? | Test whether the intended operating states are reachable. Return changed flows and loads to affected systems. |
| [Energy performance](performance.md#energy-and-comparison) | What energy is consumed, transferred or recovered over a defined period and service level? | Reconcile source, distribution, auxiliary and end-use boundaries. Keep peak capacity distinct from integrated consumption. |
| [Acoustics and vibration](performance.md#sound-and-vibration) | Which source, transmission path and receiver determine exposure? | Trace airborne and structure-borne paths. Return attenuation, isolation and resulting space or pressure changes to development. |

## Building interfaces

| Owner | Decision | Consequence to follow |
| --- | --- | --- |
| [Spatial coordination](installation.md#route-geometry) | Where do routes, equipment, insulation, supports, openings and reserved clearances fit together? | Check plans and sections against actual elevations, structure, other services and occupied space. Return route changes to the network. |
| [Constructability](installation.md#coordination-and-openings) | Can each assembly reach its position and be supported, joined, insulated and tested in the available sequence? | Identify temporary space, lifting, connection and access needs before fixing geometry. |
| [Maintainability](installation.md#access-and-replacement) | Can operators inspect, isolate, clean, service, remove and replace components while preserving required service? | Check access from approach to removal path, including shutdown dependencies and reinstatement. |
| [Interdisciplinary interfaces](delivery.md#interface-assignments) | Which quantities and states must cross the HVAC boundary, and who confirms them? | Exchange enclosure and shaft assumptions with architecture, openings and loads with structure, power and signals with electrical and automation teams, drains and makeup with plumbing, and scenarios with fire specialists. |

The adjacent discipline owns its design. HVAC owns the demand it imposes and how the confirmed response changes performance. Use [coordination](../operations/coordination.md) to reconcile disputed values and [evidence conventions](evidence.md#method-ownership) to extend a subject without repeating its dependencies.
