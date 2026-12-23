import unittest
from io import BytesIO
from math import exp, sin

from models.circle import Circle
from operations.deformation import deform_circle
from operations.plot_deformation import DeformationPlot
from operations.runge_kutta import RungeKutta3
from variant11 import CENTER, RADIUS, STEP, X_LIMITS, Y_LIMITS


class DeformationTests(unittest.TestCase):
    def test_final_boundary_matches_exact_solution(self):
        body = deform_circle(
            Circle(CENTER, RADIUS), RungeKutta3(STEP),
            boundary_count=12, spacing=1.0,
        )
        scale1 = exp(sin(2) / 2)
        scale2 = exp(0.5)
        for start, end in zip(body.initial_boundary, body.final_boundary):
            with self.subTest(start=start):
                self.assertAlmostEqual(end.x1, start.x1 * scale1, delta=1e-6)
                self.assertAlmostEqual(end.x2, start.x2 * scale2, delta=1e-6)
        self.assertEqual(len(body.initial_inside), len(body.final_inside))
        self.assertGreater(len(body.initial_inside), 0)


class DeformationPlotTests(unittest.TestCase):
    def test_plot_uses_common_scale_and_two_bodies(self):
        body = deform_circle(
            Circle(CENTER, RADIUS), RungeKutta3(STEP),
            boundary_count=24, spacing=1.0,
        )
        fig = DeformationPlot().draw(body)
        ax = fig.axes[0]
        self.assertEqual(ax.get_aspect(), 1)
        self.assertEqual(ax.get_xlim(), X_LIMITS)
        self.assertEqual(ax.get_ylim(), Y_LIMITS)
        curves = [line for line in ax.lines if len(line.get_xdata()) > 1]
        self.assertEqual(len(curves), 2)
        labels = [text.get_text() for text in ax.get_legend().get_texts()]
        self.assertEqual(len(labels), 4)
        output = BytesIO()
        fig.savefig(output, format="png", dpi=60)
        self.assertTrue(output.getvalue().startswith(b"\x89PNG"))


if __name__ == "__main__":
    unittest.main()
