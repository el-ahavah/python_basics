"""Tests for merge_sorted_arrays."""

import unittest
from dsa.merge_sorted_arrays import merge_sorted_arrays


class TestMergeSortedArrays(unittest.TestCase):
    def test_interleaved_inputs(self):
        self.assertEqual(merge_sorted_arrays([1, 3, 5], [2, 4, 6]), [1, 2, 3, 4, 5, 6])

    def test_empty_inputs(self):
        self.assertEqual(merge_sorted_arrays([], [1, 2]), [1, 2])
        self.assertEqual(merge_sorted_arrays([], []), [])

    def test_duplicates_and_negative_values(self):
        self.assertEqual(merge_sorted_arrays([-3, 0, 2], [-3, 1, 2]), [-3, -3, 0, 1, 2, 2])

    def test_inputs_are_not_modified(self):
        first, second = [1, 4], [2, 3]
        merge_sorted_arrays(first, second)
        self.assertEqual(first, [1, 4])
        self.assertEqual(second, [2, 3])


if __name__ == "__main__":
    unittest.main()
