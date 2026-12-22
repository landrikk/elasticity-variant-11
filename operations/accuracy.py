"""Сравнение метода Рунге–Кутты с точным решением варианта 11."""

from math import exp, hypot, log2, sin

from models.point import Point
from models.trajectory import Trajectory
from operations.runge_kutta import RungeKutta3
from variant11 import SAMPLE_POINTS, STEP


def exact_position(initial: Point, t: float) -> Point:
    """Решение при x(0) = initial, полученное разделением переменных."""
    return Point(initial.x1 * exp(sin(2 * t) / 2), initial.x2 * exp(t**2 / 2))


def max_error(path: Trajectory) -> float:
    """Максимальное расстояние до точного решения по всем узлам траектории."""
    if path.times[0] != 0:
        raise ValueError("Для сравнения нужно начальное положение при t=0")
    error = 0.0
    for t, point in zip(path.times, path.points):
        exact = exact_position(path.points[0], t)
        error = max(error, hypot(point.x1 - exact.x1, point.x2 - exact.x2))
    return error


def sample_error(h: float) -> float:
    """Наибольшая из ошибок для пяти начальных положений."""
    solver = RungeKutta3(h)
    return max(max_error(solver.integrate(p)) for p in SAMPLE_POINTS.values())


def main() -> None:
    print("   Шаг h      Ошибка E(h)   Порядок")
    previous = None
    for h in (4 * STEP, 2 * STEP, STEP, STEP / 2, STEP / 4):
        error = sample_error(h)
        order = "—" if previous is None else f"{log2(previous / error):.4f}"
        print(f"{h:8.4f}    {error:12.6e}   {order:>7}")
        previous = error


if __name__ == "__main__":
    main()
