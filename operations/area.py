"""Изменение площади круга в поле скоростей варианта 11."""

import csv
from dataclasses import dataclass
from math import exp, isclose, pi, sin
from pathlib import Path

from models.circle import Circle
from operations.runge_kutta import RungeKutta3
from variant11 import CENTER, RADIUS, REPORT_TIMES, STEP


@dataclass(frozen=True)
class AreaSample:
    """Численная и точная площади в одном узле сетки."""

    t: float
    numerical: float
    exact: float

    @property
    def absolute_error(self) -> float:
        return abs(self.numerical - self.exact)


def exact_area(circle: Circle, t: float) -> float:
    """Начальная площадь, умноженная на якобиан отображения движения."""
    return pi * circle.radius**2 * exp((sin(2 * t) + t**2) / 2)


def area_history(circle: Circle, solver: RungeKutta3) -> tuple[AreaSample, ...]:
    """Рассчитать площадь по двум диаметрам на всей временной сетке.

    В этом поле координаты изменяются независимо. Горизонтальный и
    вертикальный диаметры переходят в главные оси эллипса.
    """
    right, top, left, bottom = (
        solver.integrate(p) for p in circle.boundary_points(4)
    )
    samples = []
    for i, t in enumerate(right.times):
        a = (right.points[i].x1 - left.points[i].x1) / 2
        b = (top.points[i].x2 - bottom.points[i].x2) / 2
        samples.append(AreaSample(t, pi * a * b, exact_area(circle, t)))
    return tuple(samples)


def write_csv(samples: tuple[AreaSample, ...], output: Path) -> None:
    """Сохранить значения для таблиц и повторного построения графика."""
    with output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(("t", "area_rk3", "area_exact", "absolute_error"))
        for row in samples:
            writer.writerow((row.t, row.numerical, row.exact, row.absolute_error))


def main() -> None:
    samples = area_history(Circle(CENTER, RADIUS), RungeKutta3(STEP))
    print("   t       Площадь RK3       Точная площадь     Абс. ошибка")
    for row in samples:
        if any(isclose(row.t, t) for t in (0, *REPORT_TIMES)):
            print(f"{row.t:4.2f}  {row.numerical:16.9f}  {row.exact:19.9f}  "
                  f"{row.absolute_error:14.3e}")
    print(f"Рост площади в {samples[-1].numerical / samples[0].numerical:.6f} раза")
    print(f"Максимальная ошибка: {max(s.absolute_error for s in samples):.3e}")
    output = Path("docs/area.csv")
    output.parent.mkdir(exist_ok=True)
    write_csv(samples, output)
    print(f"Таблица сохранена в {output}")


if __name__ == "__main__":
    main()
