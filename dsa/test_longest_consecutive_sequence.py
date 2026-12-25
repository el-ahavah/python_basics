"""Tests for longest_consecutive."""

import unittest
from dsa.longest_consecutive_sequence import longest_consecutive


class TestLongestConsecutive(unittest.TestCase):
    def test_standard_examples(self):
        self.assertEqual(longest_consecutive([100, 4, 200, 1, 3, 2]), 4)
        self.assertEqual(longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]), 9)

    def test_empty_and_single_value(self):
        self.assertEqual(longest_consecutive([]), 0)
        self.assertEqual(longest_consecutive([8]), 1)

    def test_duplicates_and_negative_values(self):
        self.assertEqual(longest_consecutive([1, 2, 2, 3, -2, -1]), 3)


if __name__ == "__main__":
    unittest.main()
