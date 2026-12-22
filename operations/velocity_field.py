"""Поле скоростей варианта 11."""

from dataclasses import dataclass
from math import cos

from models.point import Point


@dataclass(frozen=True)
class VelocityField:
    """Поле скоростей в фиксированный момент времени t."""

    t: float

    def velocity_at(self, point: Point) -> tuple[float, float]:
        """Вернуть компоненты скорости (v1, v2) в заданной точке."""
        # По условию v1 = -A(t) * x1, где A(t) = -cos(2t).
        v1 = cos(2 * self.t) * point.x1
        v2 = self.t * point.x2
        return v1, v2
