# Preliminary HVAC calculators

Use [state](#state) and [mix](#mix) for moist air, [water](#water) and [return](#return) for hydronic duties, [peak](#peak) for simultaneous load and [section](#section) for velocity and loss. Each example is one complete input. Conditions, rates and coefficients belong to the example.

## Invocation and scope

From the HVAC skill directory, use Python 3 with the standard library. Run `python -B scripts/calculators.py --help` for command names. For example, save the [peak](#peak) object as `case.json` and pass it on standard input.

```sh
python -B scripts/calculators.py peak < case.json
```

In PowerShell use `Get-Content -Raw -Encoding utf8 case.json | python -B -X utf8 scripts/calculators.py peak` with the appropriate interpreter. Use the same pattern for any command. Each success returns one JSON object with `calculator`, `preliminary: true`, `inputs` and `results`. A rejected input for a valid command returns exit status 2, a JSON error on stderr and no result. Command syntax errors use the command-line help format.

Use exactly the fields shown, including on every repeated row. Supply finite JSON numbers in the named units. Duplicate, missing and unknown fields, numeric strings, booleans, empty arrays and nonfinite results are rejected. Check conditions, units and consistent revisions before use. Numeric range checks cannot discover a flow in the wrong units or a mismatched time axis. The methods use floating-point arithmetic. Keep adequate precision and compare results at the resolution warranted by the inputs.

## state

Apply the [moist air properties](air-treatment.md#moist-air-properties) at dry bulb 0–40 °C, relative humidity fraction 0–1 and ordinary building absolute pressure in kPa above saturation pressure. Use the actual site pressure. Here `da` denotes dry air.

```json
{"dry_bulb_C":24,"rh_fraction":0.50,"pressure_kPa_abs":101.325}
```

Expect about 0.009293 kg water/kg dry air, 47.80 kJ/kg dry air, 0.8544 m³/kg dry air and 12.95 °C dew point. `dew_point_C` is null for dry air or a vapor pressure below saturation at 0 °C. Distinguish those cases using the humidity ratio. For a subzero dew or frost point select a property method covering the required phase.

For both `state` and `mix`, a relative vapor-pressure difference of at most 10⁻¹⁴ from saturation at 0 °C counts as equality for dew point only. This accommodates floating-point roundoff when reconstructing relative humidity. It does not model a subzero phase. The identical-stream check perturbs pressure by 10⁻⁸ on either side and allows 10⁻¹² °C absolute error in the positive result, well below the approximately 10⁻⁷ °C change being tested.

## mix

For [adiabatic mixing](air-treatment.md#mixing-and-recovery), use one common absolute pressure and one or more states in the `state` range. Each flow is kg dry air/s. For an actual volume rate divide by that stream's specific volume first. Validate every inlet, including closed ones. Total flow must be positive. If all inlets with positive flow have the same state, preserve that state exactly and add the flows.

```json
{"pressure_kPa_abs":101.325,"streams":[
  {"dry_air_kg_s":0.45,"dry_bulb_C":32,"rh_fraction":0.60},
  {"dry_air_kg_s":1.05,"dry_bulb_C":24,"rh_fraction":0.50}
]}
```

The 30% outdoor dry-air fraction gives 1.50 kg dry air/s, 26.43 °C, relative humidity 0.5525 and 1.2974 m³/s. Check both vapor and enthalpy transport against the separate inlet states. The [coil example](air-treatment.md#coil-selection) continues from this state. Equal dry-air masses saturated at 0 and 40 °C produce a supersaturated single-phase prediction. The command rejects that case because a separate condensate and energy balance is needed.

## water

For a single liquid with known mean properties use [hydronic duty](plant.md#hydronic-duty). Supply nonnegative duty magnitude and strictly positive heat capacity, absolute temperature difference and density. The caller establishes fluid, operating range and heating or cooling direction.

```json
{"duty_kW":41.8,"cp_kJ_kg_K":4.18,"delta_t_K":5,"density_kg_m3":1000}
```

The result is 2 kg/s and 0.002 m³/s, or 7.2 m³/h. Doubling the temperature difference halves the required flow with fixed duty and properties. A near-zero temperature difference can make inferred flow unreliable. Zero duty gives zero required thermal flow. Minimum circulation and equipment constraints remain separate.

## return

Mix [parallel return streams](plant.md#hydronic-duty) of the same single-phase fluid with constant common heat capacity and negligible heat exchange at the junction. Enter nonnegative mass flows with a positive total. Include any bypass as its own stream. Every temperature must exceed absolute zero. Verify liquid state and property validity independently.

```json
{"branches":[{"mass_kg_s":0.1,"return_C":42},{"mass_kg_s":0.2,"return_C":39}]}
```

The mixed return is 40 °C at 0.30 kg/s. With 45 °C supply and 4.2 kJ/(kg·K), the branch duties sum to 6.30 kW, equal to the duty on the common difference of 5 K. Adding a 0.10 kg/s bypass at 45 °C raises the mixed return to 41.25 °C. Use enthalpy mixing for significant property changes.

## peak

For [coincident demand](loads.md#coincident-demand), provide one nonempty array per contribution. Values are nonnegative kW on the same boundary, with the same time basis and identical index ordering. Align schedules before calculation. Keep opposing services separate unless the actual recovery process establishes a common net duty.

```json
{"profiles_kW":[[8,3],[2,7]]}
```

Both steps total 10 kW. The result includes `peak_kW` of 10, zero-based `peak_indices` of [0, 1] and `sum_individual_peaks_kW` of 15. Changing the second profile to [7, 2] puts both maxima at step 0 and raises the peak to 15 kW. Ties use equality of computed totals. Inspect near-ties against uncertainty. A peak is a rate, and integrating energy requires interval durations.

## section

Use [pressure loss](networks.md#pressure-loss) for one steady, constant-density section. Supply nonnegative actual flow magnitude, straight length and summed local loss coefficient. Free area, hydraulic diameter, density and the **Darcy** factor must be positive. Use the same section velocity for every K. At constant density a coefficient based on another speed contributes `K_ref (u_ref/u_section)²` on this basis at nonzero flow. Recalculate for changed splits. Separate devices with their own pressure curves.

```json
{"flow_m3_s":0.8,"free_area_m2":0.2,"hydraulic_diameter_m":0.4444444444444444,
 "length_m":18,"density_kg_m3":1.2,"darcy_factor":0.01916,"k_at_section_velocity":2}
```

A clear 500 × 400 mm duct gives 4 m/s and velocity pressure 9.6 Pa. Straight friction of 7.4494 Pa plus 19.2 Pa local loss gives 26.6494 Pa. Halving flow gives one quarter of this loss only if the supplied coefficients remain fixed. The caller determines geometry, friction regime and fitting data. This calculation omits elevation, endpoint changes, leakage and interacting paths. Use [network selection](networks.md#fan-and-pump-selection) before specifying machinery.

## Verification

Run `python -B -X utf8 -m unittest discover -s scripts -p 'test_calculators.py' -v` from the skill directory. The tests exercise all six documented inputs through the CLI, independent numerical controls, changed conditions and invalid inputs. They check the arithmetic and interface. Measured performance, product suitability and regulatory compliance need separate evidence.
