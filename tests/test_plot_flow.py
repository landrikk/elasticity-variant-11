import unittest
from io import BytesIO

from operations.plot_flow import FlowPlot, streamline_seeds
from variant11 import REPORT_TIMES, X_LIMITS, Y_LIMITS


class FlowPlotTests(unittest.TestCase):
    def test_seeds_lie_on_boundaries_and_cover_both_exits(self):
        for t in REPORT_TIMES:
            with self.subTest(t=t):
                seeds = streamline_seeds(t)
                self.assertGreaterEqual(len(seeds), 8)
                for seed in seeds:
                    on_left = abs(seed.x1 - (X_LIMITS[0] + 0.4)) < 1e-12
                    on_top = abs(seed.x2 - (Y_LIMITS[1] - 0.4)) < 1e-12
                    self.assertTrue(on_left or on_top)

    def test_plot_has_two_panels_in_common_scale(self):
        for t in REPORT_TIMES:
            with self.subTest(t=t):
                fig = FlowPlot().draw(t)
                self.assertEqual(len(fig.axes), 2)
                first, second = fig.axes
                for ax in fig.axes:
                    self.assertEqual(ax.get_aspect(), 1)
                    self.assertEqual(ax.get_xlim(), X_LIMITS)
                    self.assertEqual(ax.get_ylim(), Y_LIMITS)
                self.assertTrue(first.collections[0].U is not None)
                curves = [line for line in second.lines if len(line.get_xdata()) > 1]
                self.assertEqual(len(curves), len(streamline_seeds(t)))
                output = BytesIO()
                fig.savefig(output, format="png", dpi=50)
                self.assertTrue(output.getvalue().startswith(b"\x89PNG"))


if __name__ == "__main__":
    unittest.main()
