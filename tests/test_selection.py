
"""Модульные тесты для модуля calc.selection."""

import unittest
from calc.selection import statistic


class StatisticTests(unittest.TestCase):
    """Тесты вычисления k-й порядковой статистики."""

    def test_example_from_task(self):
        base = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        self.assertEqual(statistic(base[:], 1, seed=1), 11)
        self.assertEqual(statistic(base[:], 4, seed=1), 35)
        self.assertEqual(statistic(base[:], 9, seed=1), 87)

    def test_duplicates(self):
        values = [5, 2, 2, 9]
        self.assertEqual(statistic(values, 2, seed=1), 2)

    def test_single_and_small_arrays(self):
        self.assertEqual(statistic([42], 1, seed=1), 42)
        self.assertEqual(statistic([10, -5], 1, seed=2), -5)
        self.assertEqual(statistic([10, -5], 2, seed=2), 10)
        self.assertEqual(statistic([7, 7, 7, 7], 3, seed=1), 7)

    def test_sorted_and_reversed_orders(self):
        asc = [-10, -3, 0, 4, 15]
        desc = [15, 4, 0, -3, -10]
        for k in range(1, len(asc) + 1):
            with self.subTest(k=k):
                self.assertEqual(statistic(asc[:], k, seed=3), asc[k - 1])
                self.assertEqual(statistic(desc[:], k, seed=3), asc[k - 1])

    def test_all_ranks_and_seeds(self):
        arrays_to_check = [
            [5, -1, 2, 2],
            [10, 3, -7],
            [-50, 0, 50, -50, 0],
        ]
        for original in arrays_to_check:
            expected = sorted(original)
            for seed in (0, 1, 42):
                for k in range(1, len(original) + 1):
                    with self.subTest(original=original, seed=seed, k=k):
                        values = original[:]
                        result = statistic(values, k, seed=seed)
                        self.assertEqual(result, expected[k - 1])
                        self.assertEqual(sorted(values), expected)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            statistic([], 1)
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], 0)
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], -2)
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], 4)
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], 1.5)
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], True)


if __name__ == "__main__":
    unittest.main()
