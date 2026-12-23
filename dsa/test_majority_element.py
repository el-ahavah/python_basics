"""Tests for majority_element."""

import unittest
from dsa.majority_element import majority_element


class TestMajorityElement(unittest.TestCase):
    def test_majority_exists(self):
        self.assertEqual(majority_element([3, 2, 3]), 3)
        self.assertEqual(majority_element([2, 2, 1, 1, 1, 2, 2]), 2)

    def test_no_majority(self):
        self.assertIsNone(majority_element([1, 2, 3]))

    def test_empty_input(self):
        self.assertIsNone(majority_element([]))

    def test_single_item(self):
        self.assertEqual(majority_element([8]), 8)


if __name__ == "__main__":
    unittest.main()
