
"""Точка входа консольного приложения mathtool."""

import sys
import time
import cli
from calc import arrays, equation, integration, selection, series, sorting, stats


# --- Обработчики команд работ № 1 и № 2 ---

def handle_solve(args):
    """Обработчик команды solve."""
    if args.a is None and args.b is None and args.c is None:
        try:
            a = int(input("Введите A: "))
            b = int(input("Введите B: "))
            c = int(input("Введите C: "))
        except ValueError:
            raise ValueError("коэффициент не является целым числом")
    elif args.a is not None and args.b is not None and args.c is not None:
        a, b, c = args.a, args.b, args.c
    else:
        raise ValueError("укажите все три коэффициента либо ни одного")

    kind, discriminant, roots = equation.solve(a, b, c)
    print(f"Уравнение {kind}")
    if discriminant is not None:
        print(f"Дискриминант: {discriminant}")

    if len(roots) == 2:
        print(f"x1 = {roots[0]:.3f}")
        print(f"x2 = {roots[1]:.3f}")
    elif len(roots) == 1:
        print(f"x = {roots[0]:.3f}")
    else:
        print("Действительных корней нет")

    return 0


def read_numbers(source):
    """Читает вещественные числа из переданного текстового источника для команды stats."""
    values = []
    for line in source:
        for word in line.split():
            try:
                values.append(float(word))
            except ValueError:
                raise ValueError(f"{word} не является числом")
    return values


def handle_stats(args):
    """Обработчик команды stats."""
    if args.input is not None:
        try:
            with open(args.input, encoding="utf-8-sig") as handle:
                values = read_numbers(handle)
        except OSError:
            raise OSError("файл не открывается")
    else:
        values = read_numbers(sys.stdin)

    stats.validate_numbers(values)

    for label, function, form in stats.REPORT:
        result = function(values)
        if result is None:
            print(f"{label}: НЕ СУЩЕСТВУЕТ")
        else:
            print(f"{label}: {result:{form}}")

    return 0


def handle_series(args):
    """Обработчик команды series."""
    term_func, formula = series.FORMULAS[args.func]

    if args.terms is not None:
        total, count = series.sum_by_terms(term_func, args.terms)
    else:
        total, count = series.sum_by_eps(term_func, args.eps)

    print(formula)
    print(f"Слагаемых: {count}")
    print(f"Сумма ряда: {total:.{series.DIGITS}f}")

    return 0


def handle_integrate(args):
    """Обработчик команды integrate."""
    func, formula, low, high, inclusive = integration.FUNCTIONS[args.func]
    integration.validate_bounds(args.start, args.to, low, high, inclusive, args.steps)

    result = integration.integrate_left(func, args.start, args.to, args.steps)
    print(formula)
    print(f"Значение интеграла: {result:.{integration.DIGITS}f}")

    return 0


# --- Вспомогательные функции работы № 3 ---

def read_array(path):
    """Читает массив целых чисел из файла или со стандартного ввода."""
    if path is not None:
        try:
            with open(path, encoding="utf-8-sig") as handle:
                text = handle.read()
        except OSError:
            raise OSError("файл не открывается")
    else:
        print("Введите элементы массива (пустая строка для завершения):", file=sys.stderr)
        lines = []
        while True:
            try:
                line = input()
            except EOFError:
                break
            if line.strip() == "":
                break
            lines.append(line)
        text = " ".join(lines)

    words = text.replace(",", " ").split()
    values = []
    for word in words:
        try:
            values.append(int(word))
        except ValueError:
            raise ValueError(f"{word} не является целым числом")

    arrays.validate_array(values)
    return values


def write_array(values, path):
    """Выводит массив на экран или записывает его в файл одной строкой."""
    line = " ".join(str(x) for x in values)
    if path is not None:
        try:
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(line + "\n")
        except OSError:
            raise OSError("не удалось записать файл")
        print(f"Записано элементов: {len(values)} в файл {path}")
    else:
        print(line)


def measure(label, operation, parameters):
    """Измеряет время выполнения операции и выводит его в стандартный поток ошибок."""
    start = time.perf_counter()
    result = operation(*parameters)
    elapsed = time.perf_counter() - start
    print(f"Время операции {label}: {elapsed:.6f} с", file=sys.stderr)
    return result


# --- Обработчики команд работы № 3 ---

def handle_fill(args):
    """Обработчик команды fill."""
    values = arrays.fill(args.count, args.min, args.max, args.seed)
    write_array(values, args.output)
    return 0


def handle_sort(args):
    """Обработчик команды sort."""
    values = read_array(args.input)
    method = sorting.METHODS[args.method]
    descending = args.order == "desc"

    measure(f"sort ({args.method})", method, [values, descending])
    write_array(values, args.output)
    print("Массив отсортирован.")
    return 0


def handle_search(args):
    """Обработчик команды search."""
    if abs(args.value) > arrays.MAX_SEARCH:
        raise ValueError(f"искомое значение вне диапазона -{arrays.MAX_SEARCH}..{arrays.MAX_SEARCH}")

    values = read_array(args.input)
    if not arrays.is_sorted_asc(values):
        raise ValueError("массив не упорядочен по возрастанию")

    index = arrays.binary_search(values, args.value)
    if index is None:
        print(f"Значение {args.value} не найдено.")
        return 1

    print(f"Значение {args.value} имеет элемент с индексом {index + 1}.")
    return 0


# --- Обработчики команд работы № 5 ---

def handle_select(args):
    """Обработчик команды select."""
    values = read_array(args.input)
    result = selection.statistic(values, args.rank, args.seed)
    print(f"Значение порядковой статистики: {result}")
    return 0


def handle_shuffle(args):
    """Обработчик команды shuffle."""
    values = read_array(args.input)
    measure("shuffle", arrays.shuffle, [values, args.seed])
    write_array(values, args.output)
    print("Массив перемешан.")
    return 0


HANDLERS = {
    "solve": handle_solve,
    "stats": handle_stats,
    "series": handle_series,
    "integrate": handle_integrate,
    "fill": handle_fill,
    "sort": handle_sort,
    "search": handle_search,
    "select": handle_select,
    "shuffle": handle_shuffle,
}


def main(argv):
    """Главная функция приложения."""
    parser = cli.build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 0

    try:
        return HANDLERS[args.command](args)
    except (ValueError, OSError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
