"""Tests for three_sum."""

import unittest
from dsa.three_sum import three_sum


class TestThreeSum(unittest.TestCase):
    def test_standard_example(self):
        self.assertEqual(three_sum([-1, 0, 1, 2, -1, -4]), [[-1, -1, 2], [-1, 0, 1]])

    def test_no_triplets(self):
        self.assertEqual(three_sum([0, 1, 1]), [])

    def test_all_zeroes(self):
        self.assertEqual(three_sum([0, 0, 0, 0]), [[0, 0, 0]])

    def test_short_inputs(self):
        self.assertEqual(three_sum([]), [])
        self.assertEqual(three_sum([0, 0]), [])


if __name__ == "__main__":
    unittest.main()
