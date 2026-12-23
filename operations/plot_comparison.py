"""Сравнение траектории материальной точки с линией тока."""

from pathlib import Path

from matplotlib.figure import Figure
from matplotlib.lines import Line2D

from models.point import Point
from models.trajectory import Trajectory
from operations.runge_kutta import RungeKutta3
from operations.streamlines import trace_streamline
from operations.velocity_field import VelocityField
from variant11 import (
    CENTER,
    COMPARISON_TIME,
    STEP,
    X_LIMITS,
    Y_LIMITS,
)


def comparison_data() -> tuple[Trajectory, tuple[Point, ...]]:
    """Траектория центра и линия тока через его положение в момент COMPARISON_TIME."""
    path = RungeKutta3(STEP).integrate(CENTER)
    point = path.position_at(COMPARISON_TIME)
    line = trace_streamline(
        VelocityField(COMPARISON_TIME), point, step=0.01, length=8.0
    )
    return path, line


class TrajectoryStreamlinePlot:
    """Траектория точки и мгновенная линия тока через x(t*)."""

    ink = "#193553"
    trajectory_color = "#ae4919"
    streamline_color = "#08766c"

    def draw(
        self, path: Trajectory, time: float, streamline: tuple[Point, ...]
    ) -> Figure:
        fig = Figure(figsize=(9, 7.3), layout="constrained")
        ax = fig.subplots()
        ax.set_aspect("equal")
        ax.set(xlim=X_LIMITS, ylim=Y_LIMITS, xlabel="$x_1$", ylabel="$x_2$")
        ax.set_xticks(range(X_LIMITS[0], X_LIMITS[1] + 1))
        ax.set_yticks(range(Y_LIMITS[0], Y_LIMITS[1] + 1))
        ax.tick_params(colors=self.ink, length=0, pad=6)
        ax.grid(color="#e0e7ed", linewidth=0.8)
        ax.set_axisbelow(True)
        for spine in ax.spines.values():
            spine.set_color("#b6c7d4")

        ax.plot(
            [p.x1 for p in path.points],
            [p.x2 for p in path.points],
            color=self.trajectory_color, linewidth=2.3, zorder=2,
        )
        ax.plot(
            [p.x1 for p in streamline],
            [p.x2 for p in streamline],
            color=self.streamline_color, linewidth=2.0,
            linestyle=(0, (6, 3)), zorder=3,
        )

        start = path.position_at(0)
        end = path.points[-1]
        ax.plot(
            start.x1, start.x2, marker="o", markersize=7, markeredgewidth=1.6,
            markeredgecolor=self.trajectory_color, markerfacecolor="white",
            linestyle="none", zorder=4,
        )
        ax.plot(
            end.x1, end.x2, marker="D", markersize=7, markeredgewidth=1.2,
            markeredgecolor=self.trajectory_color,
            markerfacecolor=self.trajectory_color, linestyle="none", zorder=4,
        )
        ax.annotate(
            "t = 0", (start.x1, start.x2), xytext=(9, -13),
            textcoords="offset points", ha="left", va="top",
            color=self.trajectory_color, size=11,
        )
        ax.annotate(
            "t = 1", (end.x1, end.x2), xytext=(11, -2),
            textcoords="offset points", ha="left", va="center",
            color=self.trajectory_color, size=11,
        )

        point = path.position_at(time)
        ax.plot(
            point.x1, point.x2, marker="o", markersize=11,
            markeredgewidth=1.8, markeredgecolor=self.ink,
            markerfacecolor="white", linestyle="none", zorder=5,
        )
        ax.annotate(
            "x(t*)", (point.x1, point.x2), xytext=(22, 16),
            textcoords="offset points", ha="left", va="bottom",
            color=self.ink, weight="bold", size=12,
            arrowprops=dict(arrowstyle="-", color=self.ink, linewidth=0.8,
                            shrinkA=1, shrinkB=5),
        )

        time_text = f"{time:g}".replace(".", ",")
        keys = [
            Line2D([], [], color=self.trajectory_color, linewidth=2.3,
                   label="Траектория материальной точки C"),
            Line2D([], [], color=self.streamline_color, linewidth=2.0,
                   linestyle=(0, (6, 3)),
                   label=f"Линия тока при $t_* = {time_text}$"),
            Line2D([], [], marker="o", linestyle="none", markersize=9,
                   markerfacecolor="white", markeredgecolor=self.ink,
                   markeredgewidth=1.8, label="Положение $x(t_*)$"),
        ]
        ax.legend(handles=keys, loc="upper right", frameon=False,
                  labelcolor=self.ink, handlelength=2.4)
        return fig


def main() -> None:
    path, line = comparison_data()
    fig = TrajectoryStreamlinePlot().draw(path, COMPARISON_TIME, line)
    output = Path("docs/streamline-comparison.png")
    output.parent.mkdir(exist_ok=True)
    fig.savefig(output, dpi=220)
    print(f"График сохранён в {output}")


if __name__ == "__main__":
    main()
