import unittest
from math import pi

from models.point import Point
from operations.velocity_field import VelocityField


class VelocityFieldTests(unittest.TestCase):
    def test_initial_velocity_at_center(self):
        field = VelocityField(t=0)
        self.assertEqual(field.velocity_at(Point(-5, 3)), (-5, 0))

    def test_velocity_at_two_points_at_same_time(self):
        # При t = π/6 множитель cos(2t) равен 1/2.
        field = VelocityField(t=pi / 6)
        for point in (Point(-7, 3), Point(-5, 5)):
            with self.subTest(point=point):
                v1, v2 = field.velocity_at(point)
                self.assertAlmostEqual(v1, point.x1 / 2)
                self.assertAlmostEqual(v2, pi * point.x2 / 6)

    def test_horizontal_velocity_changes_direction(self):
        point = Point(-5, 3)
        v1, _ = VelocityField(t=pi / 4).velocity_at(point)
        self.assertAlmostEqual(v1, 0)
        self.assertGreater(VelocityField(t=1).velocity_at(point)[0], 0)
