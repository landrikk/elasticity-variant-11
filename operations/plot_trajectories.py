"""Построение траекторий в плоскости физических координат."""

from pathlib import Path
from typing import Mapping

from matplotlib.figure import Figure
from matplotlib.lines import Line2D

from models.trajectory import Trajectory
from operations.runge_kutta import RungeKutta3
from variant11 import REPORT_TIMES, SAMPLE_POINTS, STEP, X_LIMITS, Y_LIMITS


class TrajectoryPlot:
    """Рисунок с общей шкалой координат и отметками времени из задания."""

    markers = {0.0: "o", **dict(zip(REPORT_TIMES, ("s", "^", "D")))}
    ink = "#193553"

    def draw(self, paths: Mapping[str, Trajectory]) -> Figure:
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

        for label, path in paths.items():
            color = "#ae4919" if label == "C" else "#08766c"
            ax.plot([p.x1 for p in path.points], [p.x2 for p in path.points],
                    color=color, linewidth=2.2)
            start = path.position_at(0)
            ax.annotate(label, (start.x1, start.x2), xytext=(-5, -9), ha="center", va="top",
                        textcoords="offset points", color=color, weight="bold", size=12)
            for t, marker in self.markers.items():
                p = path.position_at(t)
                ax.plot(p.x1, p.x2, marker=marker, markersize=7, markeredgewidth=1.6,
                        markeredgecolor=color, markerfacecolor="white" if t == 0 else color)

        keys = [
            Line2D([], [], marker=marker, markersize=7, linestyle="none", color=self.ink,
                   markerfacecolor="white" if t == 0 else self.ink,
                   label=f"t = {t:g}".replace(".", ","))
            for t, marker in self.markers.items()
        ]
        ax.legend(handles=keys, loc="upper right", ncol=4, frameon=False,
                  labelcolor=self.ink, columnspacing=1.2, handletextpad=0.25)
        return fig


def main() -> None:
    solver = RungeKutta3(STEP)
    paths = {label: solver.integrate(p) for label, p in SAMPLE_POINTS.items()}
    fig = TrajectoryPlot().draw(paths)
    output = Path("docs/trajectories.png")
    output.parent.mkdir(exist_ok=True)
    fig.savefig(output, dpi=220)
    print(f"График сохранён в {output}")


if __name__ == "__main__":
    main()
