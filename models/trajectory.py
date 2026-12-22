"""История движения одной материальной точки."""

from bisect import bisect_left
from dataclasses import dataclass
from math import isclose, isfinite

from models.point import Point


@dataclass(frozen=True)
class Trajectory:
    """Положение points[i] соответствует моменту times[i]."""

    times: tuple[float, ...]
    points: tuple[Point, ...]

    def __post_init__(self) -> None:
        if not self.times or len(self.times) != len(self.points):
            raise ValueError("Для каждого момента нужна точка, траектория не может быть пустой")
        if not all(isfinite(t) for t in self.times):
            raise ValueError("Время должно быть конечным")
        if any(a >= b for a, b in zip(self.times, self.times[1:])):
            raise ValueError("Моменты времени должны строго возрастать")

    def position_at(self, t: float) -> Point:
        """Найти точку в узле сетки с учётом округления, без интерполяции."""
        i = bisect_left(self.times, t)
        for j in (i, i - 1):
            if 0 <= j < len(self.times) and isclose(
                self.times[j], t, rel_tol=0, abs_tol=1e-12
            ):
                return self.points[j]
        raise ValueError(f"Момент {t} отсутствует в расчётной сетке")
