"""Линии тока поля скоростей в фиксированный момент времени."""

from math import ceil, isfinite

from models.point import Point
from operations.velocity_field import VelocityField
from variant11 import STREAMLINE_STEP, X_LIMITS, Y_LIMITS


def _inside(
    point: Point,
    x_limits: tuple[float, float],
    y_limits: tuple[float, float],
) -> bool:
    return (
        x_limits[0] <= point.x1 <= x_limits[1]
        and y_limits[0] <= point.x2 <= y_limits[1]
    )


def _step(field: VelocityField, point: Point, h: float) -> Point:
    """Один шаг того же метода Рунге–Кутты по неподвижному полю."""
    k1 = field.velocity_at(point)
    second = Point(point.x1 + h * k1[0] / 2, point.x2 + h * k1[1] / 2)
    k2 = field.velocity_at(second)
    third = Point(
        point.x1 + h * (2 * k2[0] - k1[0]),
        point.x2 + h * (2 * k2[1] - k1[1]),
    )
    k3 = field.velocity_at(third)
    return Point(
        point.x1 + h * (k1[0] + 4 * k2[0] + k3[0]) / 6,
        point.x2 + h * (k1[1] + 4 * k2[1] + k3[1]) / 6,
    )


def trace_streamline(
    field: VelocityField,
    start: Point,
    step: float = STREAMLINE_STEP,
    length: float = 8.0,
    x_limits: tuple[float, float] = X_LIMITS,
    y_limits: tuple[float, float] = Y_LIMITS,
) -> tuple[Point, ...]:
    """Проследить линию тока через start в обе стороны до выхода из области."""
    if not isfinite(step) or step <= 0:
        raise ValueError("Шаг интегрирования должен быть конечным положительным числом")
    if not isfinite(length) or length <= 0:
        raise ValueError("Длина линии тока должна быть конечным положительным числом")
    if not _inside(start, x_limits, y_limits):
        raise ValueError("Начальная точка линии тока лежит вне области построения")

    count = ceil(length / step)

    def branch(h: float) -> list[Point]:
        points = []
        current = start
        for _ in range(count):
            current = _step(field, current, h)
            if not _inside(current, x_limits, y_limits):
                break
            points.append(current)
        return points

    backward = branch(-step)[::-1]
    forward = branch(step)
    return tuple(backward) + (start,) + tuple(forward)
