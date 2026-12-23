import unittest
from math import cos

from operations.field_grid import sample_velocity_grid


class FieldGridTests(unittest.TestCase):
    def test_components_at_grid_nodes(self):
        t = 0.5
        xs = (-7.0, -3.0)
        ys = (1.0, 5.0, 9.0)
        grid = sample_velocity_grid(t, xs, ys)
        self.assertEqual(grid.x, xs)
        self.assertEqual(grid.y, ys)
        self.assertEqual(len(grid.v1), len(ys))
        self.assertEqual(len(grid.v1[0]), len(xs))
        for j, y in enumerate(ys):
            for i, x in enumerate(xs):
                self.assertAlmostEqual(grid.v1[j][i], x * cos(1.0))
                self.assertAlmostEqual(grid.v2[j][i], t * y)

    def test_empty_grid_is_rejected(self):
        with self.assertRaises(ValueError):
            sample_velocity_grid(0.2, (), (1.0, 2.0))
        with self.assertRaises(ValueError):
            sample_velocity_grid(0.2, (1.0, 2.0), ())


if __name__ == "__main__":
    unittest.main()
