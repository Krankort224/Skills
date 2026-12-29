#!/usr/bin/env python3
"""Preliminary HVAC checks in explicit SI units. See references/calculators.md."""
import argparse
from decimal import Decimal
import json
import math
import sys


def fields(obj, *names):
    if not isinstance(obj, dict) or obj.keys() != set(names):
        raise ValueError(f"expected an object with exactly {', '.join(names)}")


def array(items, name):
    if not isinstance(items, list) or not items:
        raise ValueError(f"{name} must be a nonempty array")
    return items


def number(value, name, *, low=0, high=None, positive=False):
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number")
    if positive and value <= 0:
        raise ValueError(f"{name} must be positive")
    if value < low or (high is not None and value > high):
        raise ValueError(f"{name} outside supported range")
    return float(value)


def saturation(t):
    return 0.6112 * math.exp(17.67 * t / (t + 243.5))


def air(t, rh, p):
    p_ws = saturation(t)
    if p <= p_ws:
        raise ValueError("absolute pressure must exceed saturation pressure")
    pv = rh * p_ws
    w = 0.621945 * pv / (p - pv)
    dew = None
    # Mixing reconstructs RH before this last multiplication. Resolve roundoff
    # here only for dew point, preserving the vapor and energy balances.
    if math.isclose(pv, saturation(0), rel_tol=1e-14):
        dew = 0.0
    elif pv > saturation(0):
        a = math.log(pv / 0.6112)
        dew = 243.5 * a / (17.67 - a)
    return dict(dry_bulb_C=t, rh_fraction=rh, dew_point_C=dew,
                humidity_ratio_kg_kg_da=w, enthalpy_kJ_kg_da=1.006 * t + w * (2501 + 1.86 * t),
                volume_m3_kg_da=0.287042 * (t + 273.15) * (1 + 1.607858 * w) / p)


def inlet(data, pressure):
    t = number(data["dry_bulb_C"], "dry_bulb_C", high=40)
    rh = number(data["rh_fraction"], "rh_fraction", high=1)
    return air(t, rh, pressure)


def state(data):
    fields(data, "dry_bulb_C", "rh_fraction", "pressure_kPa_abs")
    return inlet(data, number(data["pressure_kPa_abs"], "pressure_kPa_abs", positive=True))


def weighted_mean(pairs, total):
    return math.fsum((mass / total) * value for mass, value in pairs)


def mix(data):
    fields(data, "pressure_kPa_abs", "streams")
    p = number(data["pressure_kPa_abs"], "pressure_kPa_abs", positive=True)
    flows = []
    for row in array(data["streams"], "streams"):
        fields(row, "dry_air_kg_s", "dry_bulb_C", "rh_fraction")
        mass = number(row["dry_air_kg_s"], "dry_air_kg_s")
        stream = inlet(row, p)  # Validate even a closed inlet.
        if mass > 0:
            flows.append((mass, stream))
    total = number(math.fsum(m for m, _ in flows), "total dry air", positive=True)
    # Avoid a round trip through enthalpy and humidity ratio for an unchanged state.
    first = flows[0][1]
    if all(stream == first for _, stream in flows):
        return dict(first, dry_air_kg_s=total, flow_m3_s=total * first["volume_m3_kg_da"])
    w = weighted_mean(((m, s["humidity_ratio_kg_kg_da"]) for m, s in flows), total)
    h = weighted_mean(((m, s["enthalpy_kJ_kg_da"]) for m, s in flows), total)
    t = (h - 2501 * w) / (1.006 + 1.86 * w)
    # Allow only roundoff at the boundaries of the single-phase calculation.
    if not -1e-12 <= t <= 40 + 1e-12:
        raise ValueError("mixed temperature outside supported range")
    t = min(40, max(0, t))
    pv = p * w / (0.621945 + w)
    rh = pv / saturation(t)
    if rh > 1 + 1e-12:
        raise ValueError("supersaturated mixture requires a phase balance")
    result = air(t, min(rh, 1), p)
    result.update(dry_air_kg_s=total, flow_m3_s=total * result["volume_m3_kg_da"])
    return result


def water(data):
    fields(data, "duty_kW", "cp_kJ_kg_K", "delta_t_K", "density_kg_m3")
    duty = number(data["duty_kW"], "duty_kW")
    cp = number(data["cp_kJ_kg_K"], "cp_kJ_kg_K", positive=True)
    dt = number(data["delta_t_K"], "delta_t_K", positive=True)
    density = number(data["density_kg_m3"], "density_kg_m3", positive=True)
    mass = duty / number(cp * dt, "specific duty", positive=True)
    if duty > 0 and mass / density == 0:
        raise ValueError("water flow below numeric range")
    return dict(mass_kg_s=mass, flow_m3_s=mass / density)


def mixed_return(data):
    fields(data, "branches")
    pairs = []
    for row in array(data["branches"], "branches"):
        fields(row, "mass_kg_s", "return_C")
        t = number(row["return_C"], "return_C", low=-273.15)
        if t == -273.15:
            raise ValueError("return_C must exceed absolute zero")
        pairs.append((number(row["mass_kg_s"], "mass_kg_s"), t))
    total = number(math.fsum(m for m, _ in pairs), "total return flow", positive=True)
    return dict(mass_kg_s=total, return_C=weighted_mean(pairs, total))


def peak(data):
    fields(data, "profiles_kW")
    rows = [[number(x, "load_kW") for x in array(row, "profile")]
            for row in array(data["profiles_kW"], "profiles_kW")]
    if len({len(row) for row in rows}) != 1:
        raise ValueError("profiles must have equal lengths")
    totals = [math.fsum(step) for step in zip(*rows)]
    maximum = max(totals)
    return dict(totals_kW=totals, peak_kW=maximum,
                peak_indices=[i for i, v in enumerate(totals) if v == maximum],
                sum_individual_peaks_kW=math.fsum(map(max, rows)))


def section(data):
    fields(data, "flow_m3_s", "free_area_m2", "hydraulic_diameter_m", "length_m",
           "density_kg_m3", "darcy_factor", "k_at_section_velocity")
    q = number(data["flow_m3_s"], "flow_m3_s")
    area = number(data["free_area_m2"], "free_area_m2", positive=True)
    diameter = number(data["hydraulic_diameter_m"], "hydraulic_diameter_m", positive=True)
    length = number(data["length_m"], "length_m")
    density = number(data["density_kg_m3"], "density_kg_m3", positive=True)
    f = number(data["darcy_factor"], "darcy_factor", positive=True)
    k = number(data["k_at_section_velocity"], "k_at_section_velocity")
    velocity = q / area
    dynamic = density * velocity**2 / 2
    straight = f * length / diameter * dynamic
    local = k * dynamic
    if q > 0 and (dynamic == 0 or (length > 0 and straight == 0) or (k > 0 and local == 0)):
        raise ValueError("section pressure below numeric range")
    return dict(velocity_m_s=velocity, velocity_pressure_Pa=dynamic,
                friction_Pa=straight, local_Pa=local, total_loss_Pa=straight + local)


COMMANDS = {"state": state, "mix": mix, "water": water, "return": mixed_return,
            "peak": peak, "section": section}


def calculate(command, data):
    if command not in COMMANDS:
        raise ValueError("unknown HVAC calculation")
    try:
        result = COMMANDS[command](data)
        json.dumps(result, allow_nan=False)
        return result
    except ArithmeticError as error:
        raise ValueError("calculation outside supported numeric range") from error


def unique_fields(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate field in JSON object")
    return obj


def parse_float(text):
    value = float(text)
    if not math.isfinite(value) or (value == 0 and Decimal(text) != 0):
        raise ValueError("number outside finite floating-point range")
    return value


def main():
    parser = argparse.ArgumentParser(description="Read one HVAC case as a JSON object from stdin.")
    parser.add_argument("command", choices=COMMANDS)
    args = parser.parse_args()
    try:
        data = json.load(sys.stdin, object_pairs_hook=unique_fields,
                         parse_float=parse_float, parse_constant=parse_float)
        result = calculate(args.command, data)
        print(json.dumps(dict(calculator=args.command, preliminary=True, inputs=data,
                              results=result), allow_nan=False, indent=2))
        return 0
    except (ValueError, RecursionError, ArithmeticError) as error:
        print(json.dumps({"error": str(error)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
