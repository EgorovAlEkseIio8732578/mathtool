
"""Модуль решения линейных и квадратных уравнений."""

import math

MAX_VALUE = 10000


def validate_coefficients(coefficients):
    """Проверяет, что коэффициенты не превышают MAX_VALUE по модулю."""
    for name, value in coefficients.items():
        if abs(value) > MAX_VALUE:
            raise ValueError(f"коэффициент {name} вне допустимого диапазона")


def solve(a, b, c):
    """Решает уравнение A*x^2 + B*x + C = 0 и возвращает вид, дискриминант и список корней."""
    validate_coefficients({"A": a, "B": b, "C": c})

    if a == 0:
        if b == 0:
            raise ValueError("это не уравнение, неизвестное отсутствует")
        x = -c / b
        return "линейное", None, [x]

    discriminant = b * b - 4 * a * c
    if discriminant > 0:
        x1 = (-b + math.sqrt(discriminant)) / (2 * a)
        x2 = (-b - math.sqrt(discriminant)) / (2 * a)
        return "квадратное", discriminant, [x1, x2]
    if discriminant == 0:
        x = -b / (2 * a)
        return "квадратное", discriminant, [x]
    return "квадратное", discriminant, []