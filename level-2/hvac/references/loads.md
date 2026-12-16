# Demand, zoning and thermal loads

Select [uses](#use-and-availability), [comfort](#conditions-at-the-receptor), [heat balance](#zone-heat-balance), [timing](#coincident-demand) or [system choice](#choose-the-service-arrangement). Work in SI on one dated building and use schedule. Examples use assumed project data.

## Use and availability

Draw a zone around spaces that can share a controlled condition at the same time. For each zone name the service, occupied and standby hours, maximum interruption, source of emissions, air transfer limits, exposure, internal gains and the point at which performance is judged. Keep a room identifier through any subdivision into calculation zones. Record whether the zone is a thermal unit, a pressure boundary or a control group. They need not coincide.

| Situation | Decision that changes | Test before combining |
|---|---|---|
| Dwelling, sleeping room, intermittently used classroom | Supply path, transfer with doors closed, peak and setback schedule | Check the occupied bedroom and the classroom during arrival, including recovery after shutdown. |
| Mixed-use building, office perimeter and core | Concurrent demands can have different signs | At the same hour test solar cooling and perimeter heating, separate sensors and usable simultaneous capacity. |
| Archive, museum, pool or moisture-producing process | Humidity or preservation may govern outside occupied hours | Trace moisture generation, fabric response, dry-air capacity and backup during a small sensible load. |
| Clinical, clean, process or kitchen space | Contaminant source, capture, air direction and permitted sharing | Obtain the process and hygiene basis. Check local capture and replacement air before returning air or combining branches. |
| High bay, assembly space, server room | Conditions at a particular height or intake and continuity of service | Compare actual occupied locations or equipment inlets, recirculation and loss of one available unit or feed. |

Example: teaching rooms need air service for 9 h/day. An archive on the same plant needs humidity control for 24 h/day. A common 9 h schedule leaves 15 h uncovered even if the plant meets the daytime peak. Compare local standby conditioning with continuous reduced flow. Check the minimum stable operating point, leakage into closed branches, isolation and energy for the extra hours. If the archive is subsequently allowed to drift, quantify its off-period limits before combining schedules.

## Conditions at the receptor

Define assessment locations, occupant activity, clothing, presence, air speed and radiant environment. Select the applicable [requirements](evidence.md#select-requirements) and method before giving a comfort verdict. For modest speeds and nearly equal radiative and convective coefficients, operative temperature is approximately the mean of air and mean radiant temperatures. More generally use `(hc Ta + hr Tr)/(hc + hr)` with consistent linearized transfer coefficients. This screens local differences. A comfort assessment must also address humidity, local drafts, radiant asymmetry and vertical gradients. Use an adaptive method only where occupant control and outdoor-history assumptions hold.

At air 22 °C, a measured mean radiant 16 °C near glazing and 22 °C at the core give approximately 19 and 22 °C under equal weights. A single core thermostat can miss the perimeter condition. Test the occupied position after correcting glazing, perimeter output or distribution. A cold pane temperature alone cannot stand in for mean radiant temperature. Send local limits to [room air distribution](ventilation.md#room-air-distribution). See [ASHRAE, Thermal Comfort](https://handbook.ashrae.org/Handbooks/F17/SI/f17_ch09/f17_ch09_si.aspx) for the heat-transfer basis.

## Zone heat balance

Choose a boundary and one sign convention. Here positive terms add heat to the zone. First establish the revision of plans, scale in two directions, orientation, level, conditioned extent and actual adjacent environment. Reconcile paired partitions and opening areas. A partial upper floor can leave one room with both exposed roof and internal ceiling. Split its surfaces and deduct openings once. Check projected areas and selected dimensions independently before comparing two calculations that share geometry.

1. For steady planar transmission, `R = Rsi + Σ(d/λ) + Rse` in m²·K/W and `U = 1/R`. Use film conditions appropriate to the assembly. Do not add films twice to a rated U. Sum `UA(Tadj − Tzone)` in watts. For parallel paths under the same temperature difference and negligible lateral conduction, use `Ueff = Σ(fi/Ri)` with area fractions summing to one. Add independent linear bridges `ΣψlΔT` and point bridges only if excluded from the field U. Ground, ventilated cavities and strong two-dimensional bridges require their own boundary models.
2. With known directional irradiance on the glazing, screen transmitted gain by `Aglass I g Fshade` in W using consistent area and optical bases. Check whether frame, angle and shade already enter the specified solar factor. Schedule occupant sensible and latent gains separately. Use actual heat released to the room from lighting and processes, excluding locally extracted or exported portions.
3. For sensible loads from air crossing the boundary, sum `ṁ cp (Tin − Tzone)` at actual conditions. Use kg/s and J/(kg·K) for W. Distinguish untreated infiltration, transfer and conditioned supply. If solving required terminal capacity, count only the load left after the separately delivered supply contribution. Assign ventilation conditioning once to the place that provides it. Link the [water balance](air-treatment.md#part-load-humidity) to the simultaneous air state.
4. A lumped sensible balance is `C dT/dt = ΣQ + Qsystem`, with C in J/K. At a fixed temperature in steady conditions the system must offset the sum. Radiant gains absorbed in surfaces may be released later. In dynamic work resolve the distribution and time lag by a validated heat balance or time-series method with preceding weather, storage and schedules. Test time-step sensitivity and initialization. Annual weather, heating design, maximum dry bulb and peak moisture can govern different decisions.
5. Sum by room and separate heating, sensible cooling and moisture duties. Compare unit-area results only after checking the denominator, area convention and load boundary. Trace differences by surface and hour. A constant factor suggests scaling or units, a localized afternoon discrepancy suggests orientation or solar storage. A missing schedule leaves recovery and peak simultaneity conditional.

**Winter check.** A 12 m² wall includes a 2 m² window. Opaque paths have R of 4 and 1 m²·K/W over 80% and 20% respectively. With 25 K to outdoors, opaque loss is `(0.8/4 + 0.2/1) × 10 × 25 = 100 W`, also 50 + 50 W by path. Averaging R would give about 73.5 W. The window at U = 1.5 adds 75 W. Uncontrolled outside air at 0.02 kg/s and 1000 J/(kg·K) adds 500 W. With other exchanges zero the required service is 675 W. If that air is instead entirely a dedicated, balanced supply delivered at room temperature, local heating falls to 175 W and the air handler carries the 500 W before recovery. If the original leakage still exists, retain both distinct paths.

## Coincident demand

Form synchronized nonnegative duty profiles per service after applying actual controls, diversity and storage. Keep independent heating and cooling arrays. Offsetting simultaneous heating with cooling needs a demonstrated recovery path with rate, temperature and availability limits. Select each terminal on its own critical state. For a shared service compute `max_t Σi Qi(t)`, retaining time and distribution. Compare against the sum of terminal maxima, which is an upper bound for that same set of profiles. Add distribution losses, plant auxiliaries and specified reserve at their own boundaries. A second generic diversity factor or margin can conceal the actual governing case.

For [8, 3] and [2, 7] kW on the same two hours the terminal maxima sum to 15 kW and the shared peak is 10 kW. Move the second peak to the first hour and it becomes 15 kW. A 12 kW source can serve the first example by capacity only. If timing is uncertain, evaluate both cases or define the required operating restriction. Verify [available plant output](plant.md#source-and-standby) and branch limits. Use the [peak calculation](calculators.md#peak).

## Choose the service arrangement

Compare options against identical zone services and operating cases. Reject unmet physical or mandatory constraints before weighing seasonal consumption, initial cost, space, sound, flexibility, outage and replacement. State which owner priorities or input changes reverse a ranking.

- A central all-air scheme carries ventilation and thermal duty together. Check shaft and return space, zoning, minimum outside air at part load, reheat and fan work. A reduced supply schedule can fail humidity control before temperature fails.
- A dedicated outdoor-air unit can serve air quality and moisture while water terminals serve local sensible duty. Check the [residual load](air-treatment.md#part-load-humidity), distribution temperatures, available ceiling area, drainage and service paths. For an active beam check primary air at minimum load.
- Local direct expansion needs verified piping limits, refrigerant safety evidence, outdoor heat rejection and an independent outdoor-air path. A district connection replaces part of the generation chain but still needs a verified supply interface and heat exchange where required.
- For natural or mixed operation test pressure paths with closed doors, weak or reversed driving force, noise or outdoor pollution, and the changeover to mechanical service. Identify who initiates changeover and what confirms success.

For example, a water terminal that frees 150 mm of ceiling space can still fail if its 12 m condensate run needs 120 mm fall at the given project slope of 0.01 and only 90 mm is available. The 30 mm deficit precedes trap and clearance allowances. Reposition the terminal or discharge, or evaluate a pumped alternative with failure handling. Revisit the [installation](installation.md#insulation-and-drainage), network, sound and energy comparison before selecting it.

**Method basis.** [ASHRAE Fundamentals, ch. 18](https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch18/F25_Ch18_si.aspx) covers weather, contributions, radiant delay and load timing. [ASHRAE Systems and Equipment, ch. 1](https://handbook.ashrae.org/Handbooks/S24/SI/s24_ch01/s24_ch01_si.aspx) supplies selection criteria and service trade-offs. Numerical cases are independent illustrations.
