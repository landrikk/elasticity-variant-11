"""Круг как материальное тело: точки тела и положение относительно осей."""

from dataclasses import dataclass
from math import cos, hypot, isfinite, pi, sin
from typing import Optional

from models.point import Point


@dataclass(frozen=True)
class Circle:
    """Круг с центром center и радиусом radius."""

    center: Point
    radius: float

    def __post_init__(self) -> None:
        if not isfinite(self.radius) or self.radius <= 0:
            raise ValueError("Радиус должен быть конечным положительным числом")

    @property
    def bounds(self) -> tuple[tuple[float, float], tuple[float, float]]:
        """Отрезки, которые круг занимает по каждой координате."""
        return (
            (self.center.x1 - self.radius, self.center.x1 + self.radius),
            (self.center.x2 - self.radius, self.center.x2 + self.radius),
        )

    @property
    def touches_axes(self) -> bool:
        """Круг касается или пересекает хотя бы одну координатную ось."""
        (x_min, x_max), (y_min, y_max) = self.bounds
        return x_min <= 0 <= x_max or y_min <= 0 <= y_max

    @property
    def quadrant(self) -> Optional[int]:
        """Номер четверти, если круг целиком лежит внутри неё, иначе None."""
        if self.touches_axes:
            return None
        (x_min, _), (y_min, _) = self.bounds
        if x_min > 0:
            return 1 if y_min > 0 else 4
        return 2 if y_min > 0 else 3

    def distance_to(self, point: Point) -> float:
        """Расстояние от точки до центра круга."""
        return hypot(point.x1 - self.center.x1, point.x2 - self.center.x2)

    def contains(self, point: Point, tolerance: float = 1e-12) -> bool:
        """Точка лежит внутри круга или на его границе с учётом допуска."""
        return self.distance_to(point) <= self.radius + tolerance

    def boundary_points(self, count: int) -> tuple[Point, ...]:
        """Равномерно распределить count материальных точек по границе."""
        if count < 3:
            raise ValueError("Для границы нужно не меньше трёх точек")
        return tuple(
            Point(
                self.center.x1 + self.radius * cos(2 * pi * k / count),
                self.center.x2 + self.radius * sin(2 * pi * k / count),
            )
            for k in range(count)
        )

    def interior_points(self, spacing: float) -> tuple[Point, ...]:
        """Узлы квадратной сетки с шагом spacing, лежащие строго внутри круга."""
        if not isfinite(spacing) or spacing <= 0:
            raise ValueError("Шаг сетки должен быть конечным положительным числом")
        n = int(self.radius // spacing)
        tolerance = 1e-12 * max(1.0, self.radius)
        points = []
        # Сетка отсчитывается от центра, поэтому сам центр всегда попадает в неё.
        for i in range(-n, n + 1):
            dx = i * spacing
            for j in range(-n, n + 1):
                dy = j * spacing
                if hypot(dx, dy) < self.radius - tolerance:
                    points.append(
                        Point(self.center.x1 + dx, self.center.x2 + dy)
                    )
        return tuple(points)

    def body_points(
        self, boundary_count: int, spacing: float
    ) -> tuple[Point, ...]:
        """Все выбранные точки тела: граница и внутренняя сетка."""
        return self.boundary_points(boundary_count) + self.interior_points(spacing)
