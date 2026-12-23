import unittest
from math import cos

from models.point import Point
from operations.streamlines import trace_streamline
from operations.velocity_field import VelocityField
from variant11 import X_LIMITS, Y_LIMITS


class StreamlineTests(unittest.TestCase):
    def test_line_stays_inside_area_and_contains_start(self):
        start = Point(-6, 4)
        line = trace_streamline(VelocityField(0.6), start, step=0.02)
        self.assertIn(start, line)
        self.assertGreater(len(line), 20)
        for point in line:
            self.assertGreaterEqual(point.x1, X_LIMITS[0])
            self.assertLessEqual(point.x1, X_LIMITS[1])
            self.assertGreaterEqual(point.x2, Y_LIMITS[0])
            self.assertLessEqual(point.x2, Y_LIMITS[1])

    def test_line_keeps_its_equation_at_three_times(self):
        for t in (0.2, 0.6, 1.0):
            with self.subTest(t=t):
                start = Point(-6, 4)
                line = trace_streamline(VelocityField(t), start, step=0.005)
                exponent = t / cos(2 * t)
                reference = start.x2 / abs(start.x1) ** exponent
                for point in line:
                    if abs(point.x1) < 1e-3:
                        continue
                    value = point.x2 / abs(point.x1) ** exponent
                    self.assertAlmostEqual(value / reference, 1, delta=1e-4)

    def test_line_at_zero_time_is_horizontal(self):
        line = trace_streamline(VelocityField(0), Point(-6, 4), step=0.01)
        for point in line:
            self.assertAlmostEqual(point.x2, 4, places=9)

    def test_invalid_parameters(self):
        field = VelocityField(0.2)
        for step in (0, -0.1, float("inf"), float("nan")):
            with self.subTest(step=step), self.assertRaises(ValueError):
                trace_streamline(field, Point(-6, 4), step=step)
        for length in (0, -1, float("inf"), float("nan")):
            with self.subTest(length=length), self.assertRaises(ValueError):
                trace_streamline(field, Point(-6, 4), length=length)
        with self.assertRaises(ValueError):
            trace_streamline(field, Point(1, 4))


if __name__ == "__main__":
    unittest.main()
