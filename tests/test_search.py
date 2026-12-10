"""Модульные тесты для двоичного поиска из модуля calc.arrays."""

import unittest
from calc.arrays import binary_search


class SearchTests(unittest.TestCase):
    """Тесты двоичного поиска по упорядоченному массиву."""

    def test_found_elements(self):
        values = [-10, -3, 0, 5, 12, 43, 81]
        for target in values:
            with self.subTest(target=target):
                index = binary_search(values, target)
                self.assertIsNotNone(index)
                self.assertEqual(values[index], target)

    def test_duplicates(self):
        values = [1, 2, 2, 2, 9]
        index = binary_search(values, 2)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 2)

    def test_missing_elements(self):
        values = [-10, -3, 0, 5, 12, 43, 81]
        for target in (-100, -4, 4, 100):
            with self.subTest(target=target):
                self.assertIsNone(binary_search(values, target))


if __name__ == "__main__":
    unittest.main()
