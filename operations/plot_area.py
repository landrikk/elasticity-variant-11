"""Площадь деформируемого круга и погрешность её численного расчёта."""

from math import isclose
from pathlib import Path

from matplotlib.figure import Figure
from matplotlib.ticker import FuncFormatter

from models.circle import Circle
from operations.area import AreaSample, area_history
from operations.runge_kutta import RungeKutta3
from variant11 import CENTER, RADIUS, REPORT_TIMES, STEP


class AreaPlot:
    """Сравнение двух решений на общей временной шкале."""

    ink = "#193553"
    teal = "#08766c"
    orange = "#ae4919"

    def draw(self, samples: tuple[AreaSample, ...]) -> Figure:
        fig = Figure(figsize=(8, 6), layout="constrained")
        area, error = fig.subplots(2, 1, sharex=True, height_ratios=(2.3, 1))
        times = [s.t for s in samples]
        area.plot(times, [s.exact for s in samples], color=self.teal,
                  linewidth=2.3, label="Точное решение")
        # Разреженные маркеры оставляют видимой почти совпадающую точную кривую.
        area.plot(times, [s.numerical for s in samples], "o", color=self.orange,
                  markerfacecolor="white", markeredgewidth=1.6,
                  markevery=max(1, len(samples) // 20), label="Рунге–Кутта")
        area.set_title("Площадь тела S(t)", loc="left", color=self.ink, weight="bold")
        area.legend(loc="upper left", framealpha=1, edgecolor="none", labelcolor=self.ink)
        area.margins(y=0.22)

        error.plot(times, [s.absolute_error * 1e6 for s in samples],
                   color=self.orange, linewidth=2)
        error.set_title("Абсолютная ошибка, в миллионных долях единицы площади",
                        color=self.ink, loc="left", fontsize=11)
        error.set_ylim(bottom=0)
        error.set_xlabel("Время t", color=self.ink)
        error.set_xticks([i / 10 for i in range(11)])
        error.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:g}".replace(".", ",")))

        for ax in (area, error):
            ax.set_xlim(-0.02, 1.02)
            ax.tick_params(colors=self.ink, length=0, pad=5)
            ax.spines[:].set_visible(False)
            ax.grid(axis="y", color="#dde6ed")
            ax.set_axisbelow(True)
            for t in REPORT_TIMES:
                ax.axvline(t, color="#b6c7d4", linestyle="--", linewidth=1, zorder=0)

        for sample in samples:
            if any(isclose(sample.t, t) for t in (0, *REPORT_TIMES)):
                alignment = {0: "left", 1: "right"}.get(sample.t, "center")
                area.annotate(f"{sample.numerical:.3f}".replace(".", ","),
                              (sample.t, sample.numerical),
                              xytext=(-3 if sample.t == 1 else 0, 16), textcoords="offset points",
                              ha=alignment,
                              color=self.ink, weight="bold",
                              bbox=dict(facecolor="white", edgecolor="none", pad=0.6))
        return fig


def main() -> None:
    samples = area_history(Circle(CENTER, RADIUS), RungeKutta3(STEP))
    output = Path("docs/area.png")
    output.parent.mkdir(exist_ok=True)
    AreaPlot().draw(samples).savefig(output, dpi=220)
    print(f"График сохранён в {output}")


if __name__ == "__main__":
    main()
