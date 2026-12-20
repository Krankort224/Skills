"""Analytical controls, changed inputs and JSON CLI checks for HVAC."""
import json
import math
from pathlib import Path
import re
import subprocess
import sys
import unittest

from calculators import COMMANDS, calculate


PRESSURE = 101.325
ROOM = dict(dry_bulb_C=24, rh_fraction=0.5)
OUTDOOR = dict(dry_bulb_C=32, rh_fraction=0.6)
WATER = dict(duty_kW=41.8, cp_kJ_kg_K=4.18, delta_t_K=5, density_kg_m3=1000)
DUCT = dict(flow_m3_s=0.8, free_area_m2=0.2, hydraulic_diameter_m=4/9,
            length_m=18, density_kg_m3=1.2, darcy_factor=0.01916, k_at_section_velocity=2)


class EngineeringTests(unittest.TestCase):
    def test_room_and_lower_pressure(self):
        room = calculate("state", dict(ROOM, pressure_kPa_abs=PRESSURE))
        self.assertAlmostEqual(room["dew_point_C"], 12.95, places=2)
        self.assertAlmostEqual(room["humidity_ratio_kg_kg_da"], 0.009293, places=6)
        self.assertAlmostEqual(room["enthalpy_kJ_kg_da"], 47.80, places=2)
        high = calculate("state", dict(ROOM, pressure_kPa_abs=85))
        self.assertGreater(high["volume_m3_kg_da"], room["volume_m3_kg_da"])
        self.assertEqual(high["dew_point_C"], room["dew_point_C"])

    def test_dry_and_saturated_limits(self):
        for rh in (0, 0.5, 1):
            result = calculate("state", dict(dry_bulb_C=0, rh_fraction=rh, pressure_kPa_abs=100))
            self.assertEqual(result["dew_point_C"], 0 if rh == 1 else None)
            if rh == 0:
                self.assertEqual(result["humidity_ratio_kg_kg_da"], 0)
                self.assertEqual(result["enthalpy_kJ_kg_da"], 0)

    def test_mix_conserves_vapor_and_energy(self):
        streams = [dict(OUTDOOR, dry_air_kg_s=0.45), dict(ROOM, dry_air_kg_s=1.05)]
        result = calculate("mix", dict(pressure_kPa_abs=PRESSURE, streams=streams))
        self.assertAlmostEqual(result["dry_bulb_C"], 26.43, places=2)
        self.assertAlmostEqual(result["rh_fraction"], 0.55252, places=5)
        self.assertAlmostEqual(result["flow_m3_s"], 1.29739, places=5)
        outside = calculate("state", dict(OUTDOOR, pressure_kPa_abs=PRESSURE))
        room = calculate("state", dict(ROOM, pressure_kPa_abs=PRESSURE))
        for key in ("humidity_ratio_kg_kg_da", "enthalpy_kJ_kg_da"):
            self.assertAlmostEqual(result[key] * 1.5, 0.45 * outside[key] + 1.05 * room[key])

    def test_mixing_at_liquid_water_boundary(self):
        for p in (85, 100, PRESSURE):
            for rh in (1, 0.9999):
                streams = [dict(dry_bulb_C=0, rh_fraction=rh, dry_air_kg_s=m) for m in (0.1, 0.2)]
                result = calculate("mix", dict(pressure_kPa_abs=p, streams=streams))
                self.assertEqual(result["dew_point_C"], 0 if rh == 1 else None)

    def test_zero_inlet_and_supersaturation(self):
        cold = dict(dry_bulb_C=0, rh_fraction=1, dry_air_kg_s=0)
        hot = dict(dry_bulb_C=40, rh_fraction=1, dry_air_kg_s=1)
        data = dict(pressure_kPa_abs=PRESSURE, streams=[cold, hot])
        result = calculate("mix", data)
        self.assertAlmostEqual(result["dew_point_C"], 40)
        cold["dry_air_kg_s"] = 1
        with self.assertRaisesRegex(ValueError, "supersaturated"):
            calculate("mix", data)

    def test_flow_and_temperature_change(self):
        result = calculate("water", WATER)
        self.assertAlmostEqual(result["mass_kg_s"], 2)
        self.assertAlmostEqual(result["flow_m3_s"], 0.002)
        self.assertAlmostEqual(calculate("water", dict(WATER, delta_t_K=10))["flow_m3_s"], 0.001)
        self.assertEqual(calculate("water", dict(WATER, duty_kW=0))["flow_m3_s"], 0)

    def test_mixed_return_with_bypass(self):
        branches = [dict(mass_kg_s=0.1, return_C=42), dict(mass_kg_s=0.2, return_C=39)]
        result = calculate("return", dict(branches=branches))
        self.assertAlmostEqual(result["return_C"], 40)
        self.assertAlmostEqual(result["mass_kg_s"] * 4.2 * (45 - result["return_C"]), 6.30)
        branches.append(dict(mass_kg_s=0.1, return_C=45))
        self.assertAlmostEqual(calculate("return", dict(branches=branches))["return_C"], 41.25)

    def test_peak_ties_and_coincidence(self):
        base = calculate("peak", dict(profiles_kW=[[8, 3], [2, 7]]))
        self.assertEqual(base, dict(totals_kW=[10, 10], peak_kW=10, peak_indices=[0, 1],
                                    sum_individual_peaks_kW=15))
        shifted = calculate("peak", dict(profiles_kW=[[8, 3], [7, 2]]))
        self.assertEqual(shifted["peak_kW"], 15)
        self.assertEqual(shifted["peak_indices"], [0])

    def test_section_pressure_and_scaling(self):
        result = calculate("section", DUCT)
        self.assertEqual(result["velocity_m_s"], 4)
        self.assertAlmostEqual(result["friction_Pa"], 7.449408)
        self.assertAlmostEqual(result["local_Pa"], 19.2)
        for ratio in (0, 0.5, 2):
            changed = calculate("section", dict(DUCT, flow_m3_s=ratio * 0.8))
            self.assertAlmostEqual(changed["total_loss_Pa"], 26.649408 * ratio**2)

    def test_invalid_schemas_and_ranges(self):
        for command, data in [
            ("state", dict(ROOM, pressure_kPa_abs=1)),
            ("state", dict(ROOM, pressure_kPa_abs=100, rh_fraction=50)),
            ("state", dict(ROOM, pressure_kPa_abs=100, dry_bulb_C=-1)),
            ("state", dict(ROOM, pressure_kPa_abs=100, dry_bulb_C=41)),
            ("mix", dict(pressure_kPa_abs=100, streams=[dict(ROOM, dry_air_kg_s=0)])),
            ("mix", dict(pressure_kPa_abs=100, streams=[dict(ROOM, dry_air_kg_s=-1)])),
            ("mix", dict(pressure_kPa_abs=100, streams=[])),
            ("return", dict(branches=[dict(return_C=10, mass_kg_s=0)])),
            ("return", dict(branches=[dict(return_C=-273.15, mass_kg_s=1)])),
            ("return", dict(branches=[dict(return_C=8, mass_kg_s=1, supply_C=12)])),
            ("water", dict(WATER, delta_t_K=0)), ("water", dict(WATER, cp_kJ_kg_K=-1)),
            ("water", dict(WATER, density_kg_m3=0)), ("peak", dict(profiles_kW=[[]])),
            ("peak", dict(profiles_kW=[[1], [1, 2]])), ("peak", dict(profiles_kW=[[-1]])),
            ("section", dict(DUCT, free_area_m2=0)), ("section", dict(DUCT, darcy_factor=0)),
            ("section", dict(DUCT, k_at_section_velocity=-1)), ("section", dict(DUCT, flow_m3_s=1e250)),
            ("section", dict(DUCT, flow_m3_s=1e-250)), ("water", dict(WATER, duty_kW=1e-322)),
            ("water", dict(WATER, cp_kJ_kg_K=1e308)), ("water", {}), ("water", []),
        ]:
            with self.subTest(command=command, data=data), self.assertRaises(ValueError):
                calculate(command, data)

    def test_non_numbers_and_overflow(self):
        for x in (None, True, "2", [], {}, math.nan, math.inf, -math.inf, 10**500):
            with self.subTest(value=x), self.assertRaises(ValueError):
                calculate("water", dict(WATER, duty_kW=x))
        with self.assertRaises(ValueError):
            calculate("peak", {"profiles_kW": [[1e308], [1e308]]})


class CommandLineTests(unittest.TestCase):
    def run_command(self, command, raw):
        script = Path(__file__).with_name("calculators.py")
        return subprocess.run([sys.executable, "-B", "-X", "utf8", str(script), command],
                              input=raw, capture_output=True, encoding="utf-8", timeout=10)

    def test_documented_inputs(self):
        guide = Path(__file__).resolve().parents[1] / "references" / "calculators.md"
        sections = guide.read_text(encoding="utf-8").split("\n## ")
        examples = {}
        for section in sections:
            match = re.search(r"```json\n(.*?)\n```", section, re.S)
            if match:
                examples[section.splitlines()[0]] = match[1]
        self.assertEqual(set(examples), set(COMMANDS))
        for command, raw in examples.items():
            with self.subTest(command=command):
                proc = self.run_command(command, raw)
                self.assertEqual(proc.returncode, 0, proc.stderr)
                self.assertEqual(proc.stderr, "")
                data = json.loads(raw)
                self.assertEqual(json.loads(proc.stdout), dict(calculator=command, preliminary=True,
                                                              inputs=data, results=calculate(command, data)))

    def test_bad_input_never_emits_results(self):
        for raw in ['{}', 'null', '{', '{"profiles_kW":[[1]],"profiles_kW":[[2]]}',
                    *('{"profiles_kW":[[' + token + ']]}' for token in
                      ('NaN', 'Infinity', '-Infinity', '1e800', '1e-800', 'false'))]:
            with self.subTest(raw=raw):
                proc = self.run_command("peak", raw)
                self.assertEqual(proc.returncode, 2)
                self.assertEqual(proc.stdout, "")
                self.assertTrue(json.loads(proc.stderr)["error"])


if __name__ == "__main__":
    unittest.main()
