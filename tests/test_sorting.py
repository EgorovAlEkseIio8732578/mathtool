"""Модульные тесты для алгоритмов сортировки из модуля calc.sorting."""

import unittest
from calc.sorting import METHODS


class SortingTests(unittest.TestCase):
    """Тесты всех семи методов сортировки в обоих направлениях."""

    def test_all_methods(self):
        samples = [list((42,)),
            [5, 2, 2, 9, -3, 0, 5],
            [-10, -5, 0, 3, 12],
            [12, 3, 0, -5, -10],
        ]
        for method_name, sort_func in METHODS.items():
            for descending in (False, True):
                for original in samples:
                    with self.subTest(method=method_name, descending=descending, original=original):
                        values = original[:]
                        result = sort_func(values, descending=descending)
                        self.assertIsNone(result)
                        self.assertEqual(values, sorted(original, reverse=descending))


if __name__ == "__main__":
    unittest.main()
