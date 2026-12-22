"""Tests for maximum_subarray."""

import unittest
from dsa.maximum_subarray import max_subarray_sum


class TestMaximumSubarray(unittest.TestCase):
    def test_mixed_values(self):
        self.assertEqual(max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6)

    def test_all_negative_values(self):
        self.assertEqual(max_subarray_sum([-3, -1, -2]), -1)

    def test_single_value(self):
        self.assertEqual(max_subarray_sum([5]), 5)

    def test_empty_list_raises_error(self):
        with self.assertRaises(ValueError):
            max_subarray_sum([])


if __name__ == "__main__":
    unittest.main()
