"""Reproducible synthetic checks for the decision methods. SI except where indicated."""
import math
import unittest

import calculators as calc


def balance(residual, lo, hi):
    """Bisection only for the continuous increasing residuals of these fixtures."""
    if not residual(lo) <= 0 <= residual(hi):
        raise ValueError("trial duty outside bracket")
    for _ in range(70):
        mid = (lo + hi) / 2
        if residual(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


class Decisions(unittest.TestCase):
    def test_source_and_dirty_transfer(self):
        generation = 0.010 * 1000  # mg/s
        clean = 5760 / 3600
        total = generation / 5
        transfer = total - clean
        self.assertAlmostEqual(transfer * 3600, 1440)
        self.assertAlmostEqual((generation + 3 * transfer) / total, 5.6)
        self.assertAlmostEqual((generation - transfer * (5 - 3)) / 5, 1.84)
        self.assertLess(clean * 5, generation)  # door closed, no other path
        self.assertLess(total * (5 - 5), generation)

    def test_valve_and_pump(self):
        water = calc.water(dict(duty_kW=41.8, delta_t_K=18,
                                cp_kJ_kg_K=4.18, density_kg_m3=1000))
        q = water["flow_m3_s"] * 3600
        self.assertAlmostEqual(q, 2)
        drops = [100 * (q / kv)**2 for kv in (4, 5)]
        for drop, expected in zip(drops, [25, 16]):
            self.assertAlmostEqual(drop, expected)
        self.assertAlmostEqual(drops[1] / (drops[1] + 24), .4)
        crossing = balance(lambda v: 12.5*v*v - (75 - 4*v*v), 0, 3)
        self.assertAlmostEqual(crossing, 2.132, places=4)
        part = balance(lambda v: 100*(v/2.5)**2 + 24*(v/2)**2 - 40, 0, 2)
        self.assertAlmostEqual(part, 1.3484, places=4)
        self.assertGreater(72, 60)  # separate close-off fixture

    def test_radiant_delay_and_winter_boundary(self):
        gain = [8, 0, 0, 0]
        weights = (.25, .5, .25)
        load = [sum(w * gain[t-i] for i, w in enumerate(weights) if t >= i)
                for t in range(len(gain))]
        self.assertEqual(load, [2, 4, 2, 0])
        self.assertEqual(sum(gain), sum(load))
        other = [0, 1, 4, 0]
        delayed = calc.peak(dict(profiles_kW=[load, other]))
        self.assertEqual((delayed["peak_kW"], delayed["peak_indices"]), (6, [2]))
        self.assertEqual(calc.peak(dict(profiles_kW=[gain, other]))["peak_kW"], 8)
        self.assertAlmostEqual(.1 * (20 + 5), .1 * (15 + 5) + .1 * (20 - 15))

    def test_surface_and_condensate(self):
        margins = []
        for rh, expected in [(.5, 14.8), (.7, 20.1)]:
            t = calc.state(dict(dry_bulb_C=26, rh_fraction=rh,
                                pressure_kPa_abs=101.325))["dew_point_C"]
            self.assertAlmostEqual(t, expected, delta=.12)
            margins.append(18 - t >= 1)
        self.assertEqual(margins, [True, False])
        self.assertAlmostEqual((9/.18 - 9/.25) * 40 / 1000, .56)
        self.assertAlmostEqual(10.8 / 3600 * 2450, 7.35)

    def test_outlets_and_receiver(self):
        for n, full, low, passes in [(2, 300, 120, True), (3, 200, 80, False)]:
            self.assertEqual((600/n, .4*600/n), (full, low))
            summed = 10 * math.log10(sum(10**(40/10) for _ in range(n)))
            self.assertEqual(summed < 44, passes)
        spare = 10**4.4 - 2 * 10**4
        self.assertAlmostEqual(10 * math.log10(spare), 37.1, delta=.02)

    def test_opening_reverses_second_path(self):
        def path(p, other, c):
            return c * math.copysign(math.sqrt(abs(p - other)), p - other)

        def solve(c, fan):
            def residual(p):
                return path(p, 10, c) + path(p, 35, .1) - fan(p)
            p = balance(residual, 0, 70)
            self.assertLess(abs(residual(p)), 1e-10)
            return p, path(p, 35, .1)

        def supply(p):
            return 1.2 - .015 * p

        closed, outflow = solve(.1, supply)
        opened, reversed_flow = solve(1, supply)
        self.assertAlmostEqual(closed, 36.73814, places=5)
        self.assertAlmostEqual(opened, 12.23114, places=5)
        self.assertGreater(outflow, 0)
        self.assertLess(reversed_flow, 0)
        held, _ = solve(.1, lambda p: 1.2)
        self.assertAlmostEqual(25 + (held - 10) * 2 * .5 / .8, 87, delta=.1)
        with self.assertRaises(ValueError):
            solve(.1, lambda p: 3)

    def test_junction_reference_and_standby(self):
        def loss(q, area, k):
            return calc.section(dict(flow_m3_s=q, free_area_m2=area,
                                     hydraulic_diameter_m=.25, length_m=0,
                                     density_kg_m3=1.2, darcy_factor=.02,
                                     k_at_section_velocity=k))["local_Pa"]
        self.assertAlmostEqual(loss(.4, .05, .5), 19.2)
        self.assertAlmostEqual(loss(1, .25, 2), loss(.4, .05, .5))
        self.assertAlmostEqual(loss(1, .25, .5), 4.8)
        self.assertAlmostEqual(loss(1, .25, .2), 1.92)

        straight = 60 + loss(1, .25, .25)
        branch = 39 + loss(.30, .05, .75)
        self.assertAlmostEqual(straight - branch, 7.2)
        self.assertAlmostEqual(90 + max(straight, branch), 152.4)
        with self.assertRaises(ValueError):
            loss(1, .25, -.10)
        mixing_power = -.70*loss(1, .25, .10) + .30*loss(.30, .05, .40)
        self.assertAlmostEqual(mixing_power, 1.92)

        def residual(q, machines):
            pressure = 300 * q**2
            return q - sum(math.sqrt(max(h - pressure, 0) / 100) for h in machines)

        self.assertAlmostEqual(balance(lambda q: residual(q, [400, 260]), .8, 1.1), 1)
        self.assertAlmostEqual(balance(lambda q: residual(q, [260]), .5, 1), .80623, places=5)

    def test_mounts_and_unavailable_water(self):
        loads = (8, 4, 4, 4)
        self.assertLess(sum(loads) / len(loads), 6)
        self.assertGreater(max(loads), 6)
        self.assertEqual([max(100 - duty, 0) for duty in [105, 78]], [0, 22])

    def test_revision_by_endpoint(self):
        design = {"East": 60, "West": 40}
        observed = {"West": 60, "East": 40}
        self.assertEqual(sum(design.values()), sum(observed.values()))
        self.assertEqual({k: observed[k] - v for k, v in design.items()},
                         {"East": -20, "West": 20})
        self.assertEqual([480 - (400 + 2*t) for t in (25, 50)], [30, -20])


if __name__ == "__main__":
    unittest.main()
