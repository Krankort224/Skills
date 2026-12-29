# HVAC coverage and verification

Use the examples below as expected outcomes for synthetic inputs. The last column identifies evidence needed for an actual installation. Use the [applied verification matrix](verification.md) for extension cases, remaining evidence and transfer checks.

## Subject decisions

| Owner and first method | Case and decision consequence | Remaining evidence or limit |
| --- | --- | --- |
| [Building typologies](../references/loads.md#use-and-availability) | The archive loses 15 h of service on the teaching schedule. Separate standby or validate drift. | Process owner must justify permissible drift and outages. |
| [Indoor environmental conditions](../references/loads.md#conditions-at-the-receptor) | With equal transfer weights, perimeter operative temperature is 19 °C against 22 °C at the core. | Local radiant field, air speed and comfort criteria need observation. |
| [Building thermal performance](../references/loads.md#zone-heat-balance) | A 675 W winter duty splits into 175 W local and 500 W central when the air path moves. | Dynamic solar gains, ground and detailed thermal bridges need further models. |
| [Heating](../references/plant.md#room-heating) | Lowering mean temperature leaves a 2 kW rated radiator delivering about 1.03 kW. | Product curves, finish, flow, warm-up and control authority. |
| [Heat supply](../references/plant.md#source-and-standby) | The heat-pump balance point is −4 °C. Backup at −10 °C changes from 3 to 9 kW on lockout. | Actual maps, interruption limits, fuel and utility evidence. |
| [Ventilation](../references/ventilation.md#outdoor-air-and-supply) | The total outside flow can pass while one zone receives 45 instead of 90 L/s. | Distribution effectiveness, capture tests and pressure coupling. |
| [Air conditioning](../references/air-treatment.md#coil-selection) | The 1.50 kg/s dry-air case yields 22.0 kg/h condensate. Halving supply leaves room removal below 5 kg/h. | Coil map, frosting, condensate carryover and cycling. |
| [Cooling supply](../references/plant.md#cooling-and-rejection) | 80 kW evaporator plus 20 kW compression needs 100 kW rejection. Loss of the heat user reopens sink sizing. | Refrigerant properties, ratings, part load and release safeguards. |
| [Smoke control](../references/smoke.md#scenario-matrix) | Closing leaks at fixed flow raises door force above the example limit. Raising the layer from 8 to 10 m exceeds the example 30 m³/s capacity. | Approved fire, boundary, transient exposure, leakage and integrated tests. |
| [Thermodynamics and heat and mass transfer](../references/plant.md#hydronic-duty) | Parallel liquid duties sum to 6.30 kW with unequal branch temperature drops. The envelope example checks parallel thermal paths. | Property variation, phase change and multiaxial transfer. |
| [Psychrometrics](../references/air-treatment.md#moist-air-properties) | Require two-stream mass and enthalpy conservation. Supersaturation exits the single-phase solver. | Liquid-water approximation limited to 0–40 °C. |
| [Fluid mechanics](../references/networks.md#pressure-loss) | Straight and local duct losses sum to 26.65 Pa. The pipe example distinguishes closed circulation and reservoir lift. | Actual roughness, flow regimes and fitting coefficients. |
| [Engineering calculations](../references/performance.md#model-and-measurement) | The coincident peak changes from 10 to 15 kW. Opposite residuals can give zero bias at 2 K RMSE. | Model calibration needs independent data and decision-specific tolerances. |
| [Distribution networks](../references/networks.md#flow-sections) | Two equal-resistance paths miss a 60/40 split. Rebalancing changes the fan requirement. | Full loop and transient solutions, leakage and balancing data. |
| [Equipment](../references/installation.md#equipment-arrangement) | Increasing face area clears the trial velocity. The two-zone revision still fails withdrawal on one side. | Catalog selection at actual conditions and supplier geometry. |
| [Controls](../references/performance.md#control-sequences) | A thermal turndown to 180 L/s requires a new outdoor fraction or delivery path. | Controller limits, actual time series and functional tests. |
| [Energy performance](../references/performance.md#energy-and-comparison) | Recovery changes from a 500 kWh saving to a 500 kWh penalty as extra fan hours increase. | Weather, controls, tariffs and actual consumption boundary. |
| [Acoustics and vibration](../references/performance.md#sound-and-vibration) | Two 42 dB paths fail a 44 dB band limit. Added self-noise can overturn the correction. | Installed source spectra, propagation, vibration modes and measurements. |
| [Spatial coordination](../references/installation.md#route-geometry) | Area alone accepts a shaft that fails both arrangements. The route check detects an elevation violation downstream. | Survey, fabrication allowances, supports and trade geometry. |
| [Constructability](../references/installation.md#coordination-and-openings) | An opening at a wall edge lacks installation margin. A 9 m drain is short by 13 mm before trap allowances. | Connection details, lifting sequence and trade approvals. |
| [Maintainability](../references/installation.md#access-and-replacement) | A service opening must support full extraction. A 900 mm cassette fails at 850 mm. | Verified removal path and permitted service interruption. |
| [Interdisciplinary interfaces](../references/delivery.md#interface-assignments) | Transfer physical openings and operating conditions between disciplines. Distinguish diagram ownership from physical delivery. | Named recipients, revision and acceptance of actual assignments. |

## Cross-subject cases

- [Design and compare](../references/loads.md#choose-the-service-arrangement). Check whether the actual service path survives a schedule change and an unavailable source. A shifted peak can eliminate an option previously adequate by capacity. Keep ventilation and humidity feasibility separate from the heat sum.
- [Calculate and revise](../references/combined-case.md). For a balanced two-zone system the loaded filter reduces flow from 1.00 to 0.905 m³/s. At the speed limit the pressure deficit is about 20 Pa. A replacement with less resistance still needs a viable withdrawal path. Recheck reduced operation after one zone closes.
- [Prepare and review](../references/delivery.md#drawings-and-annotations). A combined 80 L/s label belongs on the common side of the tap. A new third takeoff invalidates a simplified two-terminal depiction. Reconcile expected records, reported missing evidence, placement, drawings and commissioning data. A correct total can coexist with two failed endpoints.
- [Diagnose](../references/performance.md#model-and-measurement). Vary the timing of readings and reject a cached result with changed inputs. A pulse hidden by hourly averaging needs finer evidence. A single command status cannot prove that the requested room condition was reached.
- [Select requirements](../references/requirements.md). With unknown jurisdiction the worked supply falls 18 L/s short of its brief. The legal verdict stays open. For a confirmed Russian school with an added kitchen select both activity branches and the host. Check dated sources again for a new submission or product release.

## Reproduction and maintenance

Run the [calculator checks](../references/calculators.md#verification) from the skill directory. The six commands check selected balances with declared SI inputs, including changed and invalid data. The subject methods additionally contain manual cases outside those commands. Compare with independent arithmetic and inspect the stated assumptions when modifying a case. Test that the user can reach a changed method from both its operation and its subject. Preserve the [source decisions](../sources/index.md).

The [Russian decision catalog](../references/normative/ru/index.md#coverage) separates Statutum lookups by designation from reference links. The [offline routing checks](../scripts/test_normative_routes.py) exercise card order, coverage, fallback presence and internal links. Live text availability and legal applicability require separate checks. Verification uses the documented perimeter and cross-references. A future effective date, missing official text or conflicting metadata must stay visible. Recheck actual provisions before project use. These records cover building HVAC, with conditional routes for special sectors and local rules. They do not include a complete municipal inventory, equipment approval or field validation.
