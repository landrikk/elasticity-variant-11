import unittest
from math import exp, log2, pi

from models.point import Point
from models.trajectory import Trajectory
from operations.accuracy import exact_position, max_error, sample_error
from variant11 import CENTER, STEP


class AccuracyTests(unittest.TestCase):
    def test_exact_solution_at_start_and_horizontal_turn(self):
        self.assertEqual(exact_position(CENTER, 0), CENTER)
        turn = exact_position(CENTER, pi / 4)
        self.assertAlmostEqual(turn.x1, -5 * exp(0.5))
        self.assertAlmostEqual(turn.x2, 3 * exp(pi**2 / 32))

    def test_error_includes_interior_nodes_and_both_coordinates(self):
        middle = exact_position(CENTER, 0.5)
        shifted = Point(middle.x1 + 3, middle.x2 + 4)
        path = Trajectory((0, 0.5, 1), (CENTER, shifted, exact_position(CENTER, 1)))
        self.assertAlmostEqual(max_error(path), 5)

    def test_third_order_on_sample_points(self):
        coarse = sample_error(2 * STEP)
        fine = sample_error(STEP)
        self.assertLess(fine, 1e-6)
        self.assertAlmostEqual(log2(coarse / fine), 3, delta=0.05)
