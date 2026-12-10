"""Модуль численного интегрирования методом левых прямоугольников."""

import math

MIN_STEPS = 1
MAX_STEPS = 100000
DIGITS = 4


def f_ratio(x):
    """Подынтегральная функция F(x) = x / (x + 1)."""
    return x / (x + 1)


def f_root(x):
    """Подынтегральная функция F(x) = sqrt(x^2 + 1)."""
    return math.sqrt(x * x + 1)


# Таблица функций: имя -> (функция, формула, левая граница, правая граница, границы допустимы)
FUNCTIONS = {
    "ratio": (f_ratio, "F(x) = x / (x + 1)", 0.0, 20.0, True),
    "root": (f_root, "F(x) = sqrt(x^2 + 1)", -5.0, 5.0, False),
}


def validate_bounds(a, b, low, high, inclusive, steps):
    """Проверяет пределы интегрирования и количество шагов."""
    if not (math.isfinite(a) and math.isfinite(b)):
        raise ValueError("предел интегрирования не является конечным числом")
    if a >= b:
        raise ValueError("начальный предел не меньше конечного")

    if inclusive:
        out_of_bounds = (a < low or a > high or b < low or b > high)
    else:
        out_of_bounds = (a <= low or a >= high or b <= low or b >= high)

    if out_of_bounds:
        raise ValueError("предел вне промежутка")

    if not (MIN_STEPS <= steps <= MAX_STEPS):
        raise ValueError("количество шагов вне диапазона")


def integrate_left(func, a, b, steps):
    """Вычисляет определённый интеграл методом левых прямоугольников."""
    dx = (b - a) / steps
    result = 0
    for i in range(steps):
        x = a + i * dx
        result += func(x) * dx
    return result
