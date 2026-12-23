"""Перенос материальных точек круга за интервал 0 ≤ t ≤ 1."""

from dataclasses import dataclass

from models.circle import Circle
from models.point import Point
from operations.runge_kutta import RungeKutta3


@dataclass(frozen=True)
class BodyDeformation:
    """Начальные и конечные положения границы и внутренних точек тела."""

    initial_boundary: tuple[Point, ...]
    initial_inside: tuple[Point, ...]
    final_boundary: tuple[Point, ...]
    final_inside: tuple[Point, ...]


def deform_circle(
    circle: Circle,
    solver: RungeKutta3,
    boundary_count: int = 120,
    spacing: float = 0.5,
) -> BodyDeformation:
    """Проследить за границей и внутренними точками круга до t = 1."""
    initial_boundary = circle.boundary_points(boundary_count)
    initial_inside = circle.interior_points(spacing)

    def final_positions(points: tuple[Point, ...]) -> tuple[Point, ...]:
        return tuple(solver.integrate(point).points[-1] for point in points)

    return BodyDeformation(
        initial_boundary=initial_boundary,
        initial_inside=initial_inside,
        final_boundary=final_positions(initial_boundary),
        final_inside=final_positions(initial_inside),
    )
