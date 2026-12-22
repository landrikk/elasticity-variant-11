"""Общие параметры для численного эксперимента и графиков варианта 11."""

from models.point import Point

STEP = 0.01
REPORT_TIMES = (0.2, 0.6, 1.0)
CENTER = Point(-5, 3)
# Контрольная выборка для проверки метода и иллюстрации движения.
SAMPLE_POINTS = {
    "C": CENTER,
    "A": Point(-7, 3),
    "B": Point(-3, 3),
    "D": Point(-5, 1),
    "E": Point(-5, 5),
}
