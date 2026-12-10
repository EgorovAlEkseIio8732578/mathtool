"""Модульные тесты для функции shuffle из модуля calc.arrays."""

import unittest
from calc.arrays import shuffle


class ShuffleTests(unittest.TestCase):
    """Тесты перемешивания массива алгоритмом Фишера–Йетса."""

    def test_composition(self):
        original = [2, 2, -1, 5]
        values = original[:]
        result = shuffle(values, seed=1)
        self.assertIsNone(result)
        self.assertEqual(sorted(values), sorted(original))

    def test_edge_cases(self):
        empty = []
        self.assertIsNone(shuffle(empty, seed=1))
        self.assertEqual(empty, [])

        single = [7]
        self.assertIsNone(shuffle(single, seed=1))
        self.assertEqual(single, [7])

        identical = [4, 4, 4, 4, 4]
        self.assertIsNone(shuffle(identical, seed=1))
        self.assertEqual(identical, [4, 4, 4, 4, 4])

    def test_reproducibility(self):
        original = [12, 71, 35, 80, 61, 50, 87, 11, 20, 35]
        first = original[:]
        second = original[:]
        shuffle(first, seed=42)
        shuffle(second, seed=42)
        self.assertEqual(first, second)
        self.assertEqual(sorted(first), sorted(original))


if __name__ == "__main__":
    unittest.main()