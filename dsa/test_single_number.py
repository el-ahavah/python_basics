"""Tests for single_number."""

import unittest
from dsa.single_number import single_number


class TestSingleNumber(unittest.TestCase):
    def test_unique_value(self):
        self.assertEqual(single_number([2, 2, 1]), 1)
        self.assertEqual(single_number([4, 1, 2, 1, 2]), 4)

    def test_negative_and_zero_values(self):
        self.assertEqual(single_number([-1, -1, -2]), -2)
        self.assertEqual(single_number([0, 1, 1]), 0)

    def test_empty_input_raises_error(self):
        with self.assertRaises(ValueError):
            single_number([])

    def test_missing_unique_value_raises_error(self):
        with self.assertRaises(ValueError):
            single_number([2, 2, 3, 3])


if __name__ == "__main__":
    unittest.main()
