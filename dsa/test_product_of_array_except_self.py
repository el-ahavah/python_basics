"""Tests for product_except_self."""

import unittest
from dsa.product_of_array_except_self import product_except_self


class TestProductExceptSelf(unittest.TestCase):
    def test_positive_values(self):
        self.assertEqual(product_except_self([1, 2, 3, 4]), [24, 12, 8, 6])

    def test_zero_and_negative_values(self):
        self.assertEqual(product_except_self([-1, 1, 0, -3, 3]), [0, 0, 9, 0, 0])
        self.assertEqual(product_except_self([0, 0]), [0, 0])

    def test_single_value_and_empty_list(self):
        self.assertEqual(product_except_self([9]), [1])
        self.assertEqual(product_except_self([]), [])


if __name__ == "__main__":
    unittest.main()
