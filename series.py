
"""Модуль вычисления суммы знакочередующихся числовых рядов."""

import math

MAX_TERMS = 10000
MAX_EPS = 0.0001
MAX_ITERATIONS = 100000
DIGITS = math.ceil(-math.log10(MAX_EPS))


def sign(n):
    """Возвращает знак n-го слагаемого: +1 для нечётных, -1 для чётных."""
    if n % 2 == 0:
        return -1
    return 1


def term_sqplus(n):
    """Вычисляет n-е слагаемое ряда 1/(1^2+1) - 1/(2^2+1) + ..."""
    return sign(n) / (n * n + 1)


def term_third(n):
    """Вычисляет n-е слагаемое ряда 1/3 - 1/6 + 1/9 - ..."""
    return sign(n) / (3 * n)


# Таблица рядов: имя -> (функция слагаемого, запись формулы)
FORMULAS = {
    "sqplus": (term_sqplus, "S = 1/(1^2+1) - 1/(2^2+1) + 1/(3^2+1) - ..."),
    "third": (term_third, "S = 1/3 - 1/6 + 1/9 - ..."),
}


def sum_by_terms(term_func, count):
    """Суммирует заданное количество слагаемых ряда."""
    if not (1 <= count <= MAX_TERMS):
        raise ValueError("количество слагаемых вне диапазона")

    result = 0
    for n in range(1, count + 1):
        result += term_func(n)
    return result, count


def sum_by_eps(term_func, eps):
    """Суммирует ряд до достижения заданной точности eps."""
    if not (math.isfinite(eps) and 0 < eps <= MAX_EPS):
        raise ValueError("точность вне диапазона")

    result = 0
    n = 0
    while True:
        n += 1
        value = term_func(n)
        result += value
        if abs(value) < eps:
            return result, n
        if n >= MAX_ITERATIONS:
            raise ValueError("точность не достигнута")
