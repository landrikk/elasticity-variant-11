import unittest
from io import BytesIO

from models.circle import Circle
from operations.area import area_history
from operations.plot_area import AreaPlot
from operations.runge_kutta import RungeKutta3
from variant11 import CENTER, RADIUS, STEP


class AreaPlotTests(unittest.TestCase):
    def test_graph_shows_calculated_values_and_scaled_error(self):
        samples = area_history(Circle(CENTER, RADIUS), RungeKutta3(STEP))
        fig = AreaPlot().draw(samples)
        area, error = fig.axes
        self.assertEqual(area.get_xlim(), error.get_xlim())
        self.assertEqual(list(area.lines[0].get_ydata()), [s.exact for s in samples])
        self.assertEqual(list(area.lines[1].get_ydata()), [s.numerical for s in samples])
        self.assertEqual(list(error.lines[0].get_ydata()),
                         [s.absolute_error * 1e6 for s in samples])
        output = BytesIO()
        fig.savefig(output, format="png", dpi=60)
        self.assertTrue(output.getvalue().startswith(b"\x89PNG"))
