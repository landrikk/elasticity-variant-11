"""График начальной и деформированной формы круга."""

from pathlib import Path

from matplotlib.collections import LineCollection
from matplotlib.figure import Figure
from matplotlib.lines import Line2D

from models.circle import Circle
from operations.deformation import BodyDeformation, deform_circle
from operations.runge_kutta import RungeKutta3
from variant11 import CENTER, RADIUS, STEP, X_LIMITS, Y_LIMITS


def _closed(points):
    return tuple(points) + (points[0],)


class DeformationPlot:
    """Начальная и конечная границы тела на одних осях."""

    ink = "#193553"
    initial_color = "#08766c"
    final_color = "#ae4919"

    def draw(self, body: BodyDeformation) -> Figure:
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

        # Тонкие отрезки связывают начальное и конечное положения точек тела.
        segments = [
            [(start.x1, start.x2), (end.x1, end.x2)]
            for start, end in zip(body.initial_inside, body.final_inside)
        ]
        ax.add_collection(
            LineCollection(segments, colors="#9fb3c4", linewidths=0.7, alpha=0.7,
                           zorder=1)
        )

        for points, color, style, width in (
            (body.initial_boundary, self.initial_color, "--", 1.9),
            (body.final_boundary, self.final_color, "-", 2.3),
        ):
            closed = _closed(points)
            ax.plot([p.x1 for p in closed], [p.x2 for p in closed],
                    color=color, linestyle=style, linewidth=width, zorder=2)

        ax.scatter(
            [p.x1 for p in body.initial_inside],
            [p.x2 for p in body.initial_inside],
            s=16, facecolors="white", edgecolors=self.initial_color,
            linewidths=0.9, zorder=3,
        )
        ax.scatter(
            [p.x1 for p in body.final_inside],
            [p.x2 for p in body.final_inside],
            s=16, color=self.final_color, edgecolors="none", zorder=4,
        )

        keys = [
            Line2D([], [], color=self.initial_color, linestyle="--", linewidth=1.9,
                   label="Граница при $t = 0$"),
            Line2D([], [], color=self.final_color, linewidth=2.3,
                   label="Граница при $t = 1$"),
            Line2D([], [], marker="o", linestyle="none", markersize=6,
                   markerfacecolor="white", markeredgecolor=self.initial_color,
                   label="Точки тела при $t = 0$"),
            Line2D([], [], marker="o", linestyle="none", markersize=6,
                   color=self.final_color, label="Точки тела при $t = 1$"),
        ]
        ax.legend(handles=keys, loc="upper right", frameon=False,
                  labelcolor=self.ink, handlelength=2.2)
        return fig


def main() -> None:
    body = deform_circle(Circle(CENTER, RADIUS), RungeKutta3(STEP))
    fig = DeformationPlot().draw(body)
    output = Path("docs/deformation.png")
    output.parent.mkdir(exist_ok=True)
    fig.savefig(output, dpi=220)
    print(f"График сохранён в {output}")


if __name__ == "__main__":
    main()
