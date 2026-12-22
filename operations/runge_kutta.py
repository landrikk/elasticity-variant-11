"""Явный метод Рунге–Кутты по таблице Бутчера № 3."""

from dataclasses import dataclass
from math import isclose, isfinite

from models.point import Point
from models.trajectory import Trajectory
from operations.velocity_field import VelocityField


@dataclass(frozen=True)
class RungeKutta3:
    """Интегратор третьего порядка с постоянным шагом h."""

    h: float

    def __post_init__(self) -> None:
        if not isfinite(self.h) or self.h <= 0:
            raise ValueError("Шаг h должен быть конечным положительным числом")

    def step(self, t: float, point: Point) -> Point:
        """Вычислить положение в момент t + h по положению в момент t."""
        h = self.h
        k1 = VelocityField(t).velocity_at(point)

        midpoint = Point(
            point.x1 + h * k1[0] / 2,
            point.x2 + h * k1[1] / 2,
        )
        k2 = VelocityField(t + h / 2).velocity_at(midpoint)

        # Пробное положение для третьей стадии, коэффициенты −1 и 2.
        endpoint = Point(
            point.x1 + h * (2 * k2[0] - k1[0]),
            point.x2 + h * (2 * k2[1] - k1[1]),
        )
        k3 = VelocityField(t + h).velocity_at(endpoint)

        return Point(
            point.x1 + h * (k1[0] + 4 * k2[0] + k3[0]) / 6,
            point.x2 + h * (k1[1] + 4 * k2[1] + k3[1]) / 6,
        )

    def integrate(self, initial: Point) -> Trajectory:
        """Проследить движение от t=0 до t=1, при необходимости укоротив последний шаг."""
        times = [0.0]
        points = [initial]
        while times[-1] < 1.0:
            # Вычисляем узлы по номеру, чтобы не накапливать ошибку сложения h.
            next_t = len(times) * self.h
            solver = self
            if isclose(next_t, 1.0, rel_tol=0, abs_tol=1e-14):
                next_t = 1.0
            elif next_t > 1.0:
                next_t = 1.0
                solver = RungeKutta3(1.0 - times[-1])
            points.append(solver.step(times[-1], points[-1]))
            times.append(next_t)
        return Trajectory(tuple(times), tuple(points))
