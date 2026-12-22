import unittest
from math import exp, sin

from models.point import Point
from operations.runge_kutta import RungeKutta3


class RungeKutta3Tests(unittest.TestCase):
    def test_first_step_from_center(self):
        center = Point(-5, 3)
        result = RungeKutta3(h=0.1).step(t=0, point=center)

        # Значения по таблице № 3. Для x2 скорости равны 0, 0.15 и 0.303.
        self.assertAlmostEqual(result.x1, -5.522155265244767, places=12)
        self.assertAlmostEqual(result.x2, 3.01505, places=12)
        self.assertEqual(center, Point(-5, 3))

    def test_step_from_nonzero_time_against_exact_solution(self):
        t, h = 0.6, 0.01
        point = Point(-4, 2)
        result = RungeKutta3(h).step(t, point)

        # Интегралы коэффициентов cos(2t) и t на интервале шага.
        exact_x1 = point.x1 * exp((sin(2 * (t + h)) - sin(2 * t)) / 2)
        exact_x2 = point.x2 * exp(((t + h) ** 2 - t**2) / 2)
        self.assertAlmostEqual(result.x1, exact_x1, delta=1e-8)
        self.assertAlmostEqual(result.x2, exact_x2, delta=1e-8)

    def test_invalid_step_size(self):
        for h in (0, -0.1, float("inf"), float("nan")):
            with self.subTest(h=h), self.assertRaises(ValueError):
                RungeKutta3(h)
