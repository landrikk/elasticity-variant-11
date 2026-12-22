import unittest

from models.point import Point
from models.trajectory import Trajectory


class TrajectoryTests(unittest.TestCase):
    def setUp(self):
        self.points = (Point(-5, 3), Point(-6, 4), Point(-8, 5))
        self.path = Trajectory((0, 0.6, 1), self.points)

    def test_lookup_including_rounding(self):
        self.assertEqual(self.path.position_at(0), self.points[0])
        self.assertEqual(self.path.position_at(3 * 0.2), self.points[1])
        self.assertEqual(self.path.position_at(1), self.points[-1])

    def test_missing_time(self):
        for t in (-0.1, 0.4, 1.1):
            with self.subTest(t=t), self.assertRaises(ValueError):
                self.path.position_at(t)

    def test_invalid_samples(self):
        with self.assertRaises(ValueError):
            Trajectory((), ())
        for times in ((0, 1), (0, 1, 1), (0, 1, 0.5), (0, float("nan"), 1)):
            with self.subTest(times=times), self.assertRaises(ValueError):
                Trajectory(times, self.points)
