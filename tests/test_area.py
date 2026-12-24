import csv
import unittest
from math import exp, log2, pi, sin
from pathlib import Path
from tempfile import TemporaryDirectory

from models.circle import Circle
from models.point import Point
from operations.area import area_history, write_csv
from operations.runge_kutta import RungeKutta3
from variant11 import CENTER, RADIUS, STEP


class AreaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.circle = Circle(CENTER, RADIUS)
        cls.samples = area_history(cls.circle, RungeKutta3(STEP))

    def test_initial_and_final_areas(self):
        first, last = self.samples[0], self.samples[-1]
        self.assertAlmostEqual(first.numerical, 4 * pi)
        self.assertAlmostEqual(last.exact, 4 * pi * exp(sin(2) / 2) * exp(0.5))
        self.assertAlmostEqual(last.numerical, last.exact, delta=4e-6)

    def test_increasing_area_and_accuracy_on_whole_grid(self):
        self.assertEqual(len(self.samples), 101)
        for previous, current in zip(self.samples, self.samples[1:]):
            self.assertGreater(current.numerical, previous.numerical)
            self.assertLess(current.absolute_error, 4e-6)

    def test_translation_and_radius_scaling(self):
        # Перенос центра не влияет на площадь, удвоение радиуса увеличивает её вчетверо.
        larger = Circle(Point(-8, 6), 2 * RADIUS)
        scaled = area_history(larger, RungeKutta3(STEP))
        for a, b in zip(self.samples, scaled):
            self.assertAlmostEqual(b.numerical, 4 * a.numerical, places=10)
            self.assertAlmostEqual(b.exact, 4 * a.exact)

    def test_convergence_and_shortened_step(self):
        coarse = area_history(self.circle, RungeKutta3(2 * STEP))
        ratio = coarse[-1].absolute_error / self.samples[-1].absolute_error
        self.assertAlmostEqual(log2(ratio), 3, delta=0.05)
        partial = area_history(self.circle, RungeKutta3(0.3))
        self.assertEqual(partial[-1].t, 1)
        self.assertEqual(partial[-1].exact, self.samples[-1].exact)

    def test_csv_contains_every_sample(self):
        with TemporaryDirectory() as directory:
            output = Path(directory) / "area.csv"
            write_csv(self.samples, output)
            with output.open(encoding="utf-8") as file:
                rows = list(csv.DictReader(file))
        self.assertEqual(len(rows), len(self.samples))
        for row, sample in zip(rows, self.samples):
            self.assertEqual(float(row["t"]), sample.t)
            self.assertEqual(float(row["area_rk3"]), sample.numerical)
            self.assertEqual(float(row["area_exact"]), sample.exact)
            self.assertEqual(float(row["absolute_error"]), sample.absolute_error)
