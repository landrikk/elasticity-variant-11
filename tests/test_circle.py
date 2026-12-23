import unittest
from math import hypot

from models.circle import Circle
from models.point import Point
from variant11 import CENTER, SAMPLE_POINTS


class CircleTests(unittest.TestCase):
    def setUp(self):
        self.circle = Circle(center=CENTER, radius=2)

    def test_initial_circle_lies_in_second_quadrant(self):
        self.assertEqual(self.circle.bounds, ((-7, -3), (1, 5)))
        self.assertEqual(self.circle.quadrant, 2)
        self.assertFalse(self.circle.touches_axes)

    def test_axis_position_other_cases(self):
        self.assertTrue(Circle(Point(-2, 3), 2).touches_axes)
        self.assertIsNone(Circle(Point(-2, 3), 2).quadrant)
        self.assertEqual(Circle(Point(4, 5), 1).quadrant, 1)
        self.assertEqual(Circle(Point(-4, -5), 1).quadrant, 3)
        self.assertEqual(Circle(Point(4, -5), 1).quadrant, 4)
        self.assertTrue(Circle(Point(1, 1), 2).touches_axes)

    def test_invalid_radius(self):
        for radius in (0, -1, float("inf"), float("nan")):
            with self.subTest(radius=radius), self.assertRaises(ValueError):
                Circle(CENTER, radius)

    def test_boundary_points_are_on_the_circle(self):
        points = self.circle.boundary_points(4)
        expected = [SAMPLE_POINTS["B"], SAMPLE_POINTS["E"],
                    SAMPLE_POINTS["A"], SAMPLE_POINTS["D"]]
        for point, reference in zip(points, expected):
            self.assertAlmostEqual(point.x1, reference.x1, places=12)
            self.assertAlmostEqual(point.x2, reference.x2, places=12)
        for point in self.circle.boundary_points(36):
            self.assertAlmostEqual(self.circle.distance_to(point), 2, places=12)
            self.assertTrue(self.circle.contains(point))

    def test_interior_points_are_strictly_inside_and_include_center(self):
        points = self.circle.interior_points(0.5)
        self.assertIn(CENTER, points)
        self.assertGreater(len(points), 20)
        for point in points:
            self.assertLess(self.circle.distance_to(point), 2)
            for offset in (point.x1 - CENTER.x1, point.x2 - CENTER.x2):
                self.assertAlmostEqual(offset / 0.5, round(offset / 0.5), places=9)

    def test_interior_points_exclude_boundary_and_invalid_spacing(self):
        points = self.circle.interior_points(1)
        self.assertEqual(len(points), 9)
        for point in points:
            self.assertLess(self.circle.distance_to(point), 2)
        for spacing in (0, -0.5, float("inf"), float("nan")):
            with self.subTest(spacing=spacing), self.assertRaises(ValueError):
                self.circle.interior_points(spacing)

    def test_body_points_combine_boundary_and_interior_points(self):
        points = self.circle.body_points(8, 1)
        self.assertEqual(len(points), 8 + 9)
        self.assertEqual(len(set(points)), len(points))
        for point in points:
            self.assertTrue(self.circle.contains(point))
            self.assertLessEqual(
                hypot(point.x1 - CENTER.x1, point.x2 - CENTER.x2), 2 + 1e-12
            )
        with self.assertRaises(ValueError):
            self.circle.boundary_points(2)


if __name__ == "__main__":
    unittest.main()
