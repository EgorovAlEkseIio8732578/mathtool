
"""Модуль вычисления статистических показателей числовой последовательности."""

import math

MAX_COUNT = 20
MAX_ABS = 10000


def validate_numbers(values):
    """Проверяет список чисел на пустоту, длину, конечность и допустимый диапазон."""
    if len(values) == 0:
        raise ValueError("последовательность пуста")
    if len(values) > MAX_COUNT:
        raise ValueError("количество чисел превышает допустимое")
    for value in values:
        if not math.isfinite(value):
            raise ValueError("значение не является конечным числом")
        if abs(value) > MAX_ABS:
            raise ValueError("значение вне допустимого диапазона")


def count(values):
    """Возвращает количество чисел в последовательности."""
    return len(values)


def total_sum(values):
    """Вычисляет сумму элементов последовательности."""
    result = 0
    for value in values:
        result += value
    return result


def mean(values):
    """Вычисляет среднее арифметическое последовательности."""
    return total_sum(values) / len(values)


def sum_of_squares(values):
    """Вычисляет сумму квадратов элементов последовательности."""
    result = 0
    for value in values:
        result += value ** 2
    return result


def root_mean_square(values):
    """Вычисляет среднее квадратическое последовательности."""
    return math.sqrt(sum_of_squares(values) / len(values))


def sum_squared_deviations(values):
    """Вычисляет сумму квадратов отклонений от среднего в два прохода."""
    avg = mean(values)
    result = 0
    for value in values:
        result += (value - avg) ** 2
    return result


def variance(values):
    """Вычисляет дисперсию последовательности."""
    return sum_squared_deviations(values) / len(values)


def rms_deviation(values):
    """Вычисляет среднее квадратическое отклонение (СКО)."""
    return math.sqrt(variance(values))


def standard_deviation(values):
    """Вычисляет стандартное отклонение по N - 1 либо возвращает None."""
    if len(values) < 2:
        return None
    return math.sqrt(sum_squared_deviations(values) / (len(values) - 1))


def minimum(values):
    """Находит наименьшее значение в последовательности."""
    result = values[0]
    for value in values:
        if value < result:
            result = value
    return result


def maximum(values):
    """Находит наибольшее значение в последовательности."""
    result = values[0]
    for value in values:
        if value > result:
            result = value
    return result


def count_positive(values):
    """Подсчитывает количество положительных чисел."""
    result = 0
    for value in values:
        if value > 0:
            result += 1
    return result


def count_negative(values):
    """Подсчитывает количество отрицательных чисел."""
    result = 0
    for value in values:
        if value < 0:
            result += 1
    return result


# Таблица показателей: (подпись, функция, формат вывода)
REPORT = [
    ("Количество", count, "d"),
    ("Сумма", total_sum, ".3f"),
    ("Ср. арифм.", mean, ".3f"),
    ("Сумма кв.", sum_of_squares, ".3f"),
    ("Ср. кв.", root_mean_square, ".3f"),
    ("Дисперсия", variance, ".3f"),
    ("СКО", rms_deviation, ".3f"),
    ("Станд. откл.", standard_deviation, ".3f"),
    ("Наименьшее", minimum, ".3f"),
    ("Наибольшее", maximum, ".3f"),
    ("Положительных", count_positive, "d"),
    ("Отрицательных", count_negative, "d"),
]
