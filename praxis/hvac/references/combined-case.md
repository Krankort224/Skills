# Changing an air handler serving two zones

Use this synthetic case to trace one decision through the [air paths](ventilation.md#zones-and-air-paths), [balanced network](networks.md#parallel-paths), [plant](plant.md), controls and [issued records](delivery.md). Values are assumptions for this example. Its checks establish a design screen for the stated arrangement. Continue with [part-load pressure, water and zone isolation](field-cases.md#occupied-wing-and-evening-kitchen).

## Service and baseline

Two occupied zones need 0.60 and 0.40 m³/s supply at 16 °C, and at least 0.18 and 0.12 m³/s of outdoor air reaching them. Room temperature is 24 °C. Assume fully mixed return, equal densities of 1.20 kg/m³ for this dry sensible estimate, cp = 1.0 kJ/(kg·K), no leakage or auxiliary heat and compatible uses. Both zones operate together. A common 30% outdoor fraction supplies exactly the two outdoor duties. At steady state exhaust or relief must carry the corresponding 0.30 m³/s outdoors. Verify actual relief paths.

At these conditions air delivers 5.76 and 3.84 kW sensible cooling. With 34 °C outside, mixed temperature is 27 °C. The coil duty is 1.20 × 1.00 × (27−16) = 13.20 kW. Cross-check 9.60 kW room load plus 3.60 kW outdoor load. With a 5 K chilled-water rise and cp = 4.18 kJ/(kg·K), the water requirement is 0.632 kg/s. This excludes latent load. A humid design case reopens [moist-air selection](air-treatment.md#coil-selection) and requires actual entering states and condensate disposal.

## Filter change with fixed outer joints

The existing fan provides `360 − 120 q²` Pa at the original speed, with q in m³/s. The balanced system is `240 q²` Pa. A replacement filter at the specified loaded condition adds `80 q²` Pa. Assume unchanged balancing and initially fixed speed.

- Equating fan and network gives 0.905 m³/s, split 0.543 and 0.362. Outdoor deliveries drop to approximately 0.163 and 0.109 m³/s. Both fail. At 16 °C supply, combined sensible delivery falls to 8.68 kW. Increasing the outdoor fraction alone cannot restore that duty.
- At required flow the revised duty is 320 Pa. Write the similar fan curve as `360 n² − 120 q²` where n is the speed ratio. Required n is 1.106. At a project speed cap of 1.08 the fan can provide only 299.90 Pa at 1 m³/s. The pressure deficit is 20.10 Pa. Verify the actual curve, efficiency, motor, noise and permissible speed before treating a speed change as feasible.
- A larger face with the **same required filtration performance** is offered at 50 Pa added resistance at 1 m³/s. The total is 290 Pa, giving n = 1.067 under the same assumptions. This meets the speed condition. Confirm installed resistance, the clean-filter control range, leakage and required margin. A bypass around the filter would change the service.

## Physical and documentary closure

Keep outward flange planes, orientation, drains and neighboring branches fixed. Suppose the new cassette withdraws 900 mm toward a pipe 850 mm away. The fan calculation passes but extraction fails even before handling clearance. A handed version with 1100 mm free and a specified 150 mm additional handling envelope fits by 50 mm. Check the door swing, tools and full removal route. Recheck air paths, section order and control access after reversing the service side.

Issue the revised section and supplied configuration, the loaded duty and clean operating check, filtration evidence, pressure sensing points, electrical duty and maintenance side. Reconcile the two branch values and the outdoor fraction with the diagrams. Record the required tests at full and reduced service. If no supplier data confirm the changed face or service side, preserve the conditional decision and both open items. Do not label the installed system accepted on these calculations.

**Changed input.** With zone 2 closed, the candidate occupied duty becomes 0.60 m³/s. Recompute the branch resistance with that path closed. The original parallel coefficient no longer applies. Re-evaluate the outdoor and relief flows, coil stability, moisture and minimum equipment limits before approving the mode.
