"""Tests for binary_search."""

import unittest
from dsa.binary_search import binary_search


class TestBinarySearch(unittest.TestCase):
    def test_target_found(self):
        self.assertEqual(binary_search([1, 3, 5, 7, 9], 7), 3)
        self.assertEqual(binary_search([1, 3, 5, 7, 9], 1), 0)

    def test_target_missing(self):
        self.assertEqual(binary_search([1, 3, 5, 7, 9], 4), -1)

    def test_empty_and_single_item(self):
        self.assertEqual(binary_search([], 1), -1)
        self.assertEqual(binary_search([8], 8), 0)


if __name__ == "__main__":
    unittest.main()
