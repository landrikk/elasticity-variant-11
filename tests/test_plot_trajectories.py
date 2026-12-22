import unittest
from io import BytesIO

from operations.plot_trajectories import TrajectoryPlot
from operations.runge_kutta import RungeKutta3
from variant11 import REPORT_TIMES, SAMPLE_POINTS, STEP, X_LIMITS, Y_LIMITS


class PlotTests(unittest.TestCase):
    def test_plot_uses_common_scale_and_all_sample_paths(self):
        solver = RungeKutta3(STEP)
        paths = {name: solver.integrate(p) for name, p in SAMPLE_POINTS.items()}
        fig = TrajectoryPlot().draw(paths)
        ax = fig.axes[0]
        self.assertEqual(ax.get_aspect(), 1)
        self.assertEqual(ax.get_xlim(), X_LIMITS)
        self.assertEqual(ax.get_ylim(), Y_LIMITS)
        curves = [line for line in ax.lines if len(line.get_xdata()) > 1]
        self.assertEqual(len(curves), len(paths))
        self.assertEqual(len(ax.lines) - len(curves), len(paths) * (1 + len(REPORT_TIMES)))
        output = BytesIO()
        fig.savefig(output, format="png", dpi=60)
        self.assertTrue(output.getvalue().startswith(b"\x89PNG"))
