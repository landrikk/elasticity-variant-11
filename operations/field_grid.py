"""Значения поля скоростей в узлах прямоугольной сетки."""

from dataclasses import dataclass

from models.point import Point
from operations.velocity_field import VelocityField


@dataclass(frozen=True)
class VelocityGrid:
    """Поле на сетке x × y; v1[j][i] и v2[j][i] относятся к точке (x[i], y[j])."""

    x: tuple[float, ...]
    y: tuple[float, ...]
    v1: tuple[tuple[float, ...], ...]
    v2: tuple[tuple[float, ...], ...]


def sample_velocity_grid(
    t: float, x_values: tuple[float, ...], y_values: tuple[float, ...]
) -> VelocityGrid:
    """Вычислить обе компоненты скорости во всех узлах сетки в момент t."""
    if not x_values or not y_values:
        raise ValueError("Сетка должна содержать хотя бы один узел по каждой оси")
    field = VelocityField(t)
    rows1 = []
    rows2 = []
    for y in y_values:
        row1 = []
        row2 = []
        for x in x_values:
            v1, v2 = field.velocity_at(Point(x, y))
            row1.append(v1)
            row2.append(v2)
        rows1.append(tuple(row1))
        rows2.append(tuple(row2))
    return VelocityGrid(
        x=tuple(x_values),
        y=tuple(y_values),
        v1=tuple(rows1),
        v2=tuple(rows2),
    )
