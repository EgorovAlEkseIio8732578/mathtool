"""Модуль генерации, перемешивания, проверки и двоичного поиска в массивах целых чисел."""

import random

MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1_000_000
MAX_SEARCH = 1000


def validate_array(values):
    """Проверяет количество элементов массива и принадлежность каждого диапазону MIN_VALUE..MAX_VALUE."""
    if not (1 <= len(values) <= MAX_COUNT):
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")
    for value in values:
        if not (MIN_VALUE <= value <= MAX_VALUE):
            raise ValueError(f"значение {value} вне диапазона {MIN_VALUE}..{MAX_VALUE}")


def fill(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    """Генерирует список из count случайных целых чисел в диапазоне [low; high]."""
    if not (1 <= count <= MAX_COUNT):
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")
    if not (MIN_VALUE <= low <= MAX_VALUE and MIN_VALUE <= high <= MAX_VALUE):
        raise ValueError(f"границы значений вне диапазона {MIN_VALUE}..{MAX_VALUE}")
    if low > high:
        raise ValueError("нижняя граница больше верхней")

    random.seed(seed)
    result = []
    for _ in range(count):
        result.append(random.randint(low, high))
    return result


def shuffle(values, seed=None):
    """Перемешивает элементы списка values на месте алгоритмом Фишера–Йетса и возвращает None."""
    rng = random.Random(seed)
    for i in range(len(values) - 1, 0, -1):
        j = rng.randint(0, i)
        values[i], values[j] = values[j], values[i]


def is_sorted_asc(values):
    """Проверяет, что массив упорядочен по неубыванию (каждый элемент не больше следующего)."""
    for i in range(len(values) - 1):
        if values[i] > values[i + 1]:
            return False
    return True


def binary_search(values, target):
    """Выполняет двоичный поиск target в массиве values по возрастанию; возвращает индекс с 0 или None."""
    left = 0
    right = len(values) - 1
    while left <= right:
        mid = (left + right) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return None

