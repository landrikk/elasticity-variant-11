import unittest
from io import BytesIO
from math import hypot

from operations.plot_comparison import TrajectoryStreamlinePlot, comparison_data
from operations.velocity_field import VelocityField
from variant11 import COMPARISON_TIME, X_LIMITS, Y_LIMITS


class ComparisonTests(unittest.TestCase):
    def test_streamline_passes_through_x_at_comparison_time(self):
        path, line = comparison_data()
        point = path.position_at(COMPARISON_TIME)
        self.assertIn(point, line)
        for p in line:
            self.assertGreaterEqual(p.x1, X_LIMITS[0])
            self.assertLessEqual(p.x1, X_LIMITS[1])
            self.assertGreaterEqual(p.x2, Y_LIMITS[0])
            self.assertLessEqual(p.x2, Y_LIMITS[1])

    def test_trajectory_and_streamline_share_tangent_at_point(self):
        path, _ = comparison_data()
        point = path.position_at(COMPARISON_TIME)
        before = path.position_at(COMPARISON_TIME - 0.01)
        after = path.position_at(COMPARISON_TIME + 0.01)
        v1, v2 = VelocityField(COMPARISON_TIME).velocity_at(point)
        d1 = after.x1 - before.x1
        d2 = after.x2 - before.x2
        # Вектор скорости и симметричная хорда траектории почти параллельны.
        sine = abs(d1 * v2 - d2 * v1) / (hypot(d1, d2) * hypot(v1, v2))
        self.assertLess(sine, 1e-3)
        self.assertGreater(before.x1, point.x1)
        self.assertLess(after.x1, point.x1)

    def test_plot_contains_two_curves_and_point_marker(self):
        path, line = comparison_data()
        fig = TrajectoryStreamlinePlot().draw(path, COMPARISON_TIME, line)
        ax = fig.axes[0]
        self.assertEqual(ax.get_aspect(), 1)
        self.assertEqual(ax.get_xlim(), X_LIMITS)
        self.assertEqual(ax.get_ylim(), Y_LIMITS)
        curves = [item for item in ax.lines if len(item.get_xdata()) > 1]
        self.assertEqual(len(curves), 2)
        labels = [text.get_text() for text in ax.get_legend().get_texts()]
        self.assertEqual(len(labels), 3)
        output = BytesIO()
        fig.savefig(output, format="png", dpi=60)
        self.assertTrue(output.getvalue().startswith(b"\x89PNG"))


if __name__ == "__main__":
    unittest.main()
