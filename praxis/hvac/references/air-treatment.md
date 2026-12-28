# Moist air and air conditioning

Use [properties](#moist-air-properties) to establish each state, [mixing and recovery](#mixing-and-recovery) to find coil entry, [coil selection](#coil-selection) to reconcile equipment duties and [part-load humidity](#part-load-humidity) to test operation. Link states by actual flow direction. Identify outdoor, extract, recirculation, mixed, off-coil, after-fan, supply and room conditions separately.

## Moist air properties

For preliminary comfort calculations at ordinary building pressures, treat dry air and vapor as ideal gases. Use absolute pressure p in kPa at the site, dry-bulb temperature T in °C, relative humidity φ as a fraction and one consistent enthalpy reference. Use the following liquid-water approximation only for temperatures from 0 to 40 °C here, including the dew point when evaluated. Outside the range or near a critical limit use verified properties for the actual pressure and phase, including ice where applicable. See [ASHRAE Fundamentals, Psychrometrics](https://handbook.ashrae.org/Handbooks/F25/SI/F25_Ch01/F25_Ch01_si.aspx) and the [Bolton approximation in Markowski et al., appendix A](https://training.weather.gov/wdtd/courses/rac/severe/parameters/markowski2002.pdf#page=27).

| Quantity | Calculation |
| --- | --- |
| Saturation and vapor pressure, kPa | `p_ws = 0.6112 exp(17.67 T / (T + 243.5))` and `p_v = φ p_ws` |
| Humidity ratio, kg water/kg dry air | `W = 0.621945 p_v / (p − p_v)`. Invert with `p_v = p W / (0.621945 + W)` |
| Dew point, °C | For positive vapor pressure, `a = ln(p_v / 0.6112)` and `T_dp = 243.5 a / (17.67 − a)` |
| Enthalpy, kJ/kg dry air | `h = 1.006 T + W (2501 + 1.86 T)`. Invert with `T = (h − 2501 W) / (1.006 + 1.86 W)` |
| Specific volume, m³/kg dry air | `v = 0.287042 (T + 273.15) (1 + 1.607858 W) / p` |
| Dry-air mass flow and moist-air density | For actual q in m³/s, `G = q / v` in kg dry air/s and `ρ = (1 + W) / v` in kg moist air/m³ |

Reject invalid pressure, negative W or flow magnitudes and inconsistent state pairs. At W = 0 there is no finite dew point. Check `0 ≤ p_v < p` and compare p_v with saturation at the recovered T. A prediction above saturation requires a phase balance or corrected input. Do not clip to saturation without accounting for separated water and energy. With redundant input such as both dew point and relative humidity, compute the implied vapor pressures separately and reconcile against measurement uncertainty. Convert g/kg to kg/kg before using any equation.

## Mixing and recovery

For steady, adiabatic mixing without condensation, work or added moisture, sum dry-air mass and transport of vapor and enthalpy. For `y = W` and separately `y = h`, compute `y_mix = Σ(G_i y_i) / ΣG_i`. Recover T and φ at mixture pressure. With one nonzero inlet recover its state at equal pressure. With no flow there is no mixed state. Reference volume fractions work only when they represent the same dry-air mass basis. Relative humidity is nonlinear.

For adiabatic injection of water or steam with all added water evaporated, `W₂ = W₁ + ṁ_added/G` and `h₂ = h₁ + ṁ_added h_added/G`. Use the actual injected enthalpy at the same reference. Include unevaporated drain mass and energy separately. Test absorption distance, downstream saturation, water quality, drainage, hygiene provisions and high-limit control for the selected device. Heating alone leaves W unchanged.

For dry sensible recovery with negligible leakage, compute each heat capacity rate `C = G (1.006 + 1.86 W)` in kW/K. For effectiveness ε at the operating flow ratio, heat gained by the outdoor stream is `ε min(C_outdoor,C_extract) (T_extract − T_outdoor)`. Apply equal and opposite duty to the extract stream and check both outlet states. For example, at 5 and 23 °C, rates of 2 and 1 kW/K and ε = 0.70, transfer is 12.6 kW. The outdoor outlet is 11.3 °C and exhaust outlet 10.4 °C. If exhaust dew point is 13 °C, dry recovery is inconsistent. Use wet performance data and condensate checks. A bulk outlet above dew point still leaves cold spots to verify.

For moisture exchange, use rated sensible and latent performance at the actual flow ratio, or total recovery with an independent moisture or temperature result. Total duty alone cannot determine both leaving temperature and humidity. Recover both outlets by mass and energy balance, including transfer, leakage and purge. Check recirculation restrictions, pressure relationships, frost protection, bypass, fan losses, defrost duty and delivered outdoor air in [each mode](ventilation.md#outdoor-air-and-supply). Compare net seasonal benefit on a [common service basis](performance.md). See [ASHRAE, Air-to-Air Energy Recovery Equipment](https://handbook.ashrae.org/Handbooks/S24/SI/S24_Ch26/S24_Ch26_si.aspx).

## Coil selection

Work backward from the required room supply state through duct heat gain, fan heat and any reheat. For sensible heat addition P in kW at fixed W, `ΔT = P / [G (1.006 + 1.86 W)]`. Include only energy actually released into this stream and avoid counting motor heat twice. A fan upstream changes coil inlet. A downstream fan changes the required coil outlet.

1. For a dry coil, confirm the coldest exposed surface stays above the entering dew point with the selected margin where dry operation is required. At constant W use the sensible relation. For heating verify output at winter mixed-air conditions, startup, low entering water temperature and minimum flow. Check freeze protection under uneven mixing and loss of circulation.
2. For a wet coil use entering and leaving states from performance data. As a screening model, mix a fraction B of untreated inlet air with `1 − B` at saturation at an effective apparatus dew point. Apply [mixing](#mixing-and-recovery) to both W and h. If inferring B, compare `(h₂ − h_adp)/(h₁ − h_adp)` with the analogous W ratio where denominators are significant. Values outside 0–1 or inconsistent ratios invalidate this simple model. Establish the attainable apparatus dew point and bypass behavior at the actual face velocity, coolant conditions and wet fraction. See the [EnergyPlus coil models](https://energyplus.readthedocs.io/en/stable/guides/engineering-reference/15.2-coils.html).
3. Across the cooling section with no other exchange, storage or liquid carryover, `ṁ_drain = G (W₁ − W₂)` and `Q_air = G (h₁ − h₂)`. Positive removal gives kg/s and kW respectively. With liquid enthalpy referred to 0 °C, approximate `Q_water = Q_air − ṁ_drain 4.18 T_drain`. Check `ṁ_water = Q_water / [c_p,water (T_return − T_supply)]` for positive coolant rise. Compare independently measured or rated water and air duties at the same boundary. With small temperature rise, assess sensor uncertainty before inferring flow.
4. Verify a real selection at those simultaneous conditions. Check coil face dimensions, air and liquid resistance, fluid composition, flow range, connections, capacity, leaving humidity, condensate management and control range. For direct expansion check matched indoor and outdoor units at actual entering states, line arrangement, capacity modulation and manufacturer operating limits. Feed changed duties to [plant](plant.md), [pressure paths](networks.md#pressure-loss) and [installation](installation.md#equipment-arrangement). A calculation that echoes requested capacity cannot establish achievable outlet conditions.

**Worked process.** Use 101.325 kPa, G = 1.50 kg dry air/s and 30% outdoor dry-air mass. Assume a saturated effective point of 9 °C and B = 0.15. These are trial inputs, pending product verification.

| State | T, °C | Relative humidity, % | W, g/kg dry air | h, kJ/kg dry air |
| --- | ---: | ---: | ---: | ---: |
| Outdoor | 32 | 60 | 18.036 | 78.37 |
| Return | 24 | 50 | 9.293 | 47.80 |
| Mixed | 26.43 | 55.25 | 11.916 | 56.97 |
| Effective saturated point | 9 | 100 | 7.123 | 26.99 |
| Coil outlet | 11.63 | 92.23 | 7.842 | 31.49 |

Using unrounded values, the coil removes 22.0 kg/h of water and the air enthalpy flow falls by 38.23 kW. At a drain temperature of 10 °C the water duty is 37.97 kW, requiring 1.82 kg/s of water at a 5 K rise and 4.18 kJ/(kg·K). Achieving 16 °C supply requires 6.68 kW of total downstream sensible gain, including fan and ducts. The mixed volume flow is 1.30 m³/s and off-coil volume flow is 1.23 m³/s. Both carry the same dry-air mass.

## Part-load humidity

For one steady mixed zone with equal dry-air flows in and out and no other exchange, net room moisture removal is `G (W_room − W_supply)`. With additional transfers, infiltration or local removal, include each signed vapor flow at its own state. Keep the outdoor load treated centrally outside the room source term. Check both the moisture limit and the sensible balance at the same supply rate and temperature.

In the worked process, take return conditions as the room limit. At the calculated supply W, full airflow can remove 7.83 kg/h from the room. The rest of the coil condensate offsets outdoor moisture. With a room source of 5 kg/h and flow reduced to 0.75 kg dry air/s, unchanged supply W removes only 3.92 kg/h. The required W is at most `0.009293 − 5/(3600 × 0.75) = 0.00744` kg/kg. Reheat alone leaves the shortfall unchanged. At the original supply W a minimum of about 0.958 kg dry air/s is needed for moisture alone.

Recheck outdoor fraction, new coil entry and actual low-flow performance. Consider deeper central drying, local dehumidification or a higher supply minimum with adjusted supply temperature. Verify control during cycling, possible evaporation from a wet coil after cooling stops and the response to a failed humidity signal. For dry local terminals check [surface condensation](installation.md#insulation-and-drainage). Increasing water temperature to avoid condensation can leave insufficient sensible capacity.

## Surface cooling and moisture control

Use the most humid credible local air state and the coldest exposed surface in each mode. Check headers, supports and uninsulated fittings as well as the floor. Water temperature and finished surface temperature differ because heat flows through the assembly. Bound spatial variation and sensor error. For a preliminary one-dimensional screen q″ = (Troom,effective − Twater,mean)/(Rroom + Rassembly), Tsurface = Troom,effective − q″Rroom. Use consistent effective room and surface coefficients, resistance in m²·K/W and steady conditions. This predicts an average. Obtain the minimum over pipe runs from a validated system model or measured distribution.

At a 9 K driving difference with Rroom = 0.10 and Rassembly = 0.08, the screen gives 50 W/m². An extra 0.07 of finish resistance reduces this to 36 W/m². Over 40 m² active area that shifts 0.56 kW to the air system or another terminal. Exclude covered or unavailable area. For heating, reverse the temperature gradient and check permitted floor temperature, warm-up and local losses before increasing supply temperature.

**Humidity reversal.** Using [state](calculators.md#state) at 101.325 kPa and 26 °C, dew point rises from about 14.8 °C at 50% RH to 20.1 °C at 70%. With a 1 K illustrative margin and a measured cold spot at 18 °C, permit the first state only. A fixed minimum water temperature cannot resolve both. Test piping surfaces independently. If margin declines, raise water temperature or limit the affected circuit and confirm the residual load can be served. Alternatively dry the incoming air and verify room moisture removal and added coil duty at the same time. On missing or implausible feedback inhibit unsafe cooling, alarm, establish a valid dry state and require a stable recovery margin before resetting. Check condensation during startup and after shutoff while surfaces remain cold.

**Drain duty.** With 1 kg/s dry air and a coil humidity-ratio drop of 0.003 kg/kg, steady liquid production is 0.003 kg/s or 10.8 kg/h. A latent-energy order check at 2450 kJ/kg gives 7.35 kW. Compare with total less sensible duty under the same reference and flow, allowing for liquid enthalpy and measurement error. A sensible load change alone gives no condensate rate. Check storage, simultaneous discharge, [seal and fall](installation.md#insulation-and-drainage). If the lift pump stops, test high-level detection, alarm, safe shutdown and overflow protection. Require a revised receptor or geometry when the trap will not fit. Transfer the actual peak and discharge level to plumbing and the changed sensible and latent duties to [plant](plant.md#cooling-and-rejection).
