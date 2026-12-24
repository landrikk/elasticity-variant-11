"""Парные графики поля скоростей и линий тока для выбранных моментов."""

from math import cos, isclose
from pathlib import Path

from matplotlib.figure import Figure

from models.point import Point
from operations.field_grid import sample_velocity_grid
from operations.streamlines import trace_streamline
from operations.velocity_field import VelocityField
from variant11 import REPORT_TIMES, X_LIMITS, Y_LIMITS


def _linspace(start: float, stop: float, count: int) -> tuple[float, ...]:
    step = (stop - start) / (count - 1)
    return tuple(start + i * step for i in range(count))


def streamline_seeds(t: float) -> tuple[Point, ...]:
    """Точки на выходящих границах области, от которых строятся линии тока."""
    if t < 0:
        return ()

    x_min, x_max = X_LIMITS
    y_min, y_max = Y_LIMITS
    margin = 0.4
    seeds: list[Point] = []

    # Поток выходит через левую границу, пока cos(2t) > 0.
    # При t = π/4 из-за округления cos(2t) чуть больше нуля.
    horizontal = cos(2 * t)
    if horizontal > 0 and not isclose(horizontal, 0, abs_tol=1e-14):
        bottom = y_min + 0.6
        top = y_max - 0.6
        for y in _linspace(bottom, top, 8):
            seeds.append(Point(x_min + margin, y))

    # Вертикальная скорость положительна при t > 0, поэтому верхняя граница
    # всегда принимает линии тока.
    if t > 0:
        for x in _linspace(x_max - margin, x_min + margin, 8):
            seeds.append(Point(x, y_max - margin))
    return tuple(seeds)


def _style_axes(ax, x_limits, y_limits) -> None:
    ink = "#193553"
    ax.set_aspect("equal")
    ax.set(xlim=x_limits, ylim=y_limits, xlabel="$x_1$", ylabel="$x_2$")
    ax.set_xticks(range(x_limits[0], x_limits[1] + 1, 2))
    ax.set_yticks(range(y_limits[0], y_limits[1] + 1))
    ax.tick_params(colors=ink, length=0, pad=6)
    ax.grid(color="#e0e7ed", linewidth=0.8)
    ax.set_axisbelow(True)
    for spine in ax.spines.values():
        spine.set_color("#b6c7d4")


class FlowPlot:
    """Поле скоростей и линии тока при одном моменте t в общем масштабе."""

    ink = "#193553"
    line_color = "#08766c"

    def draw(self, t: float) -> Figure:
        fig = Figure(figsize=(12, 4.9), layout="constrained")
        field_ax, line_ax = fig.subplots(1, 2)

        xs = _linspace(X_LIMITS[0] + 0.4, X_LIMITS[1] - 0.4, 16)
        ys = _linspace(Y_LIMITS[0] + 0.4, Y_LIMITS[1] - 0.4, 12)
        grid = sample_velocity_grid(t, xs, ys)
        field_ax.quiver(
            xs, ys, grid.v1, grid.v2,
            angles="xy", scale_units="xy", scale=16, width=0.0034,
            color=self.ink, pivot="tail", alpha=0.9,
        )

        field = VelocityField(t)
        for seed in streamline_seeds(t):
            line = trace_streamline(field, seed)
            line_ax.plot(
                [p.x1 for p in line], [p.x2 for p in line],
                color=self.line_color, linewidth=1.7,
            )

        time_text = f"{t:g}".replace(".", ",")
        field_ax.set_title(f"Поле скоростей, t = {time_text}", color=self.ink)
        line_ax.set_title(f"Линии тока, t = {time_text}", color=self.ink)
        for ax in (field_ax, line_ax):
            _style_axes(ax, X_LIMITS, Y_LIMITS)
        return fig


def main() -> None:
    output_dir = Path("docs")
    output_dir.mkdir(exist_ok=True)
    for t in REPORT_TIMES:
        fig = FlowPlot().draw(t)
        output = output_dir / f"flow-{t:g}.png"
        fig.savefig(output, dpi=200)
        print(f"График сохранён в {output}")


if __name__ == "__main__":
    main()
