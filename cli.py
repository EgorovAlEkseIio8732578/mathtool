
"""Модуль разбора параметров командной строки."""

import argparse
from calc import arrays, integration, series, sorting


def build_parser():
    """Создаёт и возвращает разборщик параметров командной строки."""
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="mathtool — расчёты над уравнениями, последовательностями и массивами",
        allow_abbrev=False,
    )
    subparsers = parser.add_subparsers(dest="command", help="команды приложения")

    # Команда solve (работа № 1)
    solve_parser = subparsers.add_parser(
        "solve",
        help="решение линейного или квадратного уравнения",
        allow_abbrev=False,
    )
    solve_parser.add_argument("-a", type=int, help="коэффициент A")
    solve_parser.add_argument("-b", type=int, help="коэффициент B")
    solve_parser.add_argument("-c", type=int, help="коэффициент C")

    # Команда stats (работа № 2)
    stats_parser = subparsers.add_parser(
        "stats",
        help="вычисление показателей числовой последовательности",
        allow_abbrev=False,
    )
    stats_parser.add_argument("--input", help="имя файла с числами")

    # Команда series (работа № 2)
    series_parser = subparsers.add_parser(
        "series",
        help="вычисление суммы знакочередующегося ряда",
        allow_abbrev=False,
    )
    series_parser.add_argument(
        "--func",
        required=True,
        choices=sorted(series.FORMULAS),
        help="имя ряда",
    )
    group = series_parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--terms", type=int, help="количество слагаемых")
    group.add_argument("--eps", type=float, help="точность вычисления")

    # Команда integrate (работа № 2)
    integrate_parser = subparsers.add_parser(
        "integrate",
        help="численное интегрирование методом левых прямоугольников",
        allow_abbrev=False,
    )
    integrate_parser.add_argument(
        "--func",
        required=True,
        choices=sorted(integration.FUNCTIONS),
        help="имя подынтегральной функции",
    )
    integrate_parser.add_argument("--from", dest="start", type=float, required=True, help="нижний предел")
    integrate_parser.add_argument("--to", type=float, required=True, help="верхний предел")
    integrate_parser.add_argument("--steps", type=int, required=True, help="количество шагов")

    # Команда fill (работа № 3)
    fill_parser = subparsers.add_parser(
        "fill",
        help="генерация массива случайных целых чисел",
        allow_abbrev=False,
    )
    fill_parser.add_argument("-c", "--count", type=int, required=True, help="количество элементов")
    fill_parser.add_argument("--min", type=int, default=arrays.MIN_VALUE, help="нижняя граница значений")
    fill_parser.add_argument("--max", type=int, default=arrays.MAX_VALUE, help="верхняя граница значений")
    fill_parser.add_argument("--seed", type=int, default=None, help="начальное значение генератора")
    fill_parser.add_argument("-o", "--output", help="файл для созданного массива")

    # Команда sort (работа № 3 и № 4)
    sort_parser = subparsers.add_parser(
        "sort",
        help="сортировка массива целых чисел",
        allow_abbrev=False,
    )
    sort_parser.add_argument(
        "-m",
        "--method",
        required=True,
        choices=sorted(sorting.METHODS),
        help="метод сортировки",
    )
    sort_parser.add_argument(
        "--order",
        choices=["asc", "desc"],
        default="asc",
        help="направление сортировки (asc или desc)",
    )
    sort_parser.add_argument("-i", "--input", help="файл с исходным массивом")
    sort_parser.add_argument("-o", "--output", help="файл для отсортированного массива")

    # Команда search (работа № 3)
    search_parser = subparsers.add_parser("search",
        help="двоичный поиск в отсортированном массиве",
        allow_abbrev=False,
    )
    search_parser.add_argument("-v", "--value", type=int, required=True, help="искомое целое число")
    search_parser.add_argument("-i", "--input", help="файл с массивом по возрастанию")

    # Команда select (работа № 5)
    select_parser = subparsers.add_parser(
        "select",
        help="поиск k-й порядковой статистики массива",
        allow_abbrev=False,
    )
    select_parser.add_argument("-k", "--rank", type=int, required=True, help="номер статистики (от 1)")
    select_parser.add_argument("-i", "--input", help="файл с исходным массивом")
    select_parser.add_argument("--seed", type=int, default=None, help="начальное значение генератора")

    # Команда shuffle (работа № 5)
    shuffle_parser = subparsers.add_parser(
        "shuffle",
        help="несмещённое перемешивание массива",
        allow_abbrev=False,
    )
    shuffle_parser.add_argument("-i", "--input", help="файл с исходным массивом")
    shuffle_parser.add_argument("--seed", type=int, default=None, help="начальное значение генератора")
    shuffle_parser.add_argument("-o", "--output", help="файл для перемешанного массива")

    return parser

