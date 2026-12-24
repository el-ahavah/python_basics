"""Tests for max_area."""

import unittest
from dsa.container_with_most_water import max_area


class TestMaxArea(unittest.TestCase):
    def test_standard_example(self):
        self.assertEqual(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]), 49)

    def test_two_lines(self):
        self.assertEqual(max_area([1, 1]), 1)

    def test_increasing_heights(self):
        self.assertEqual(max_area([1, 2, 3, 4, 5]), 6)

    def test_short_input(self):
        self.assertEqual(max_area([]), 0)
        self.assertEqual(max_area([5]), 0)


if __name__ == "__main__":
    unittest.main()
