"""Модуль сортировки массивов целых чисел."""

from calc.arrays import MAX_VALUE, MIN_VALUE


def out_of_order(a, b, descending):
    """Определяет, нарушают ли два соседних элемента заданный порядок (работа № 3)."""
    if descending:
        return a < b
    return a > b


def comes_before(a, b, descending):
    """Определяет, должен ли элемент a стоять строго раньше b (работа № 4)."""
    if descending:
        return a > b
    return a < b


# --- Методы лабораторной работы № 3 ---

def bubble(values, descending=False):
    """Сортирует список методом пузырька на месте."""
    n = len(values)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if out_of_order(values[j], values[j + 1], descending):
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True
        if not swapped:
            break


def selection(values, descending=False):
    """Сортирует список методом выбора на месте."""
    n = len(values)
    for i in range(n - 1):
        best = i
        for j in range(i + 1, n):
            if out_of_order(values[best], values[j], descending):
                best = j
        values[i], values[best] = values[best], values[i]


def insertion(values, descending=False):
    """Сортирует список методом вставки на месте."""
    n = len(values)
    for i in range(1, n):
        current = values[i]
        j = i
        while j > 0 and out_of_order(values[j - 1], current, descending):
            values[j] = values[j - 1]
            j -= 1
        values[j] = current


def counting(values, descending=False):
    """Сортирует список методом подсчёта на месте."""
    counts = [0] * (MAX_VALUE - MIN_VALUE + 1)
    for value in values:
        counts[value - MIN_VALUE] += 1

    k = 0
    indices = range(len(counts))
    if descending:
        indices = reversed(indices)

    for index in indices:
        for _ in range(counts[index]):
            values[k] = index + MIN_VALUE
            k += 1


# --- Методы лабораторной работы № 4 ---

def _quick_range(values, left, right, descending):
    """Рекурсивно сортирует отрезок [left; right] с хвостовой рекурсией на большую часть."""
    while left < right:
        pivot = values[(left + right) // 2]
        i = left
        j = right

        while i <= j:
            while comes_before(values[i], pivot, descending):
                i += 1
            while comes_before(pivot, values[j], descending):
                j -= 1
            if i <= j:
                values[i], values[j] = values[j], values[i]
                i += 1
                j -= 1

        if j - left < right - i:
            if left < j:
                _quick_range(values, left, j, descending)
            left = i
        else:
            if i < right:
                _quick_range(values, i, right, descending)
            right = j


def quick(values, descending=False):
    """Сортирует список методом быстрой сортировки Хоара на месте."""
    _quick_range(values, 0, len(values) - 1, descending)


def _merge_parts(values, left, mid, right, descending):
    """Сливает два упорядоченных соседних подмассива во временный список."""
    result = []
    i = left
    j = mid + 1

    while i <= mid and j <= right:
        if comes_before(values[j], values[i], descending):
            result.append(values[j])
            j += 1
        else:
            result.append(values[i])
            i += 1

    while i <= mid:
        result.append(values[i])
        i += 1

    while j <= right:
        result.append(values[j])
        j += 1

    values[left:right + 1] = result


def _merge_range(values, left, right, descending):
    """Рекурсивно разделяет отрезок [left; right] пополам и сливает части."""
    if left >= right:
        return
    mid = (left + right) // 2
    _merge_range(values, left, mid, descending)
    _merge_range(values, mid + 1, right, descending)
    _merge_parts(values, left, mid, right, descending)

def merge(values, descending=False):
    """Сортирует список методом слияния на месте."""
    _merge_range(values, 0, len(values) - 1, descending)


def _sift_down(values, i, size, descending):
    """Просеивает элемент с индексом i вниз по куче размера size."""
    while True:
        selected = i
        for child in (2 * i + 1, 2 * i + 2):
            if child < size:
                if comes_before(values[selected], values[child], descending):
                    selected = child
        if selected == i:
            return
        values[i], values[selected] = values[selected], values[i]
        i = selected


def heap(values, descending=False):
    """Сортирует список методом пирамидальной сортировки на месте."""
    n = len(values)
    for i in range(n // 2 - 1, -1, -1):
        _sift_down(values, i, n, descending)

    for end in range(n - 1, 0, -1):
        values[0], values[end] = values[end], values[0]
        _sift_down(values, 0, end, descending)


# Таблица методов сортировки (все 7 методов из работ № 3 и № 4)
METHODS = {
    "bubble": bubble,
    "selection": selection,
    "insertion": insertion,
    "counting": counting,
    "quick": quick,
    "merge": merge,
    "heap": heap,
}