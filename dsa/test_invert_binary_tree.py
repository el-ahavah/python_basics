"""Tests for invert_tree."""

import unittest
from dsa.invert_binary_tree import build_tree, invert_tree, level_order_values


class TestInvertTree(unittest.TestCase):
    def test_inverts_complete_tree(self):
        root = build_tree([4, 2, 7, 1, 3, 6, 9])
        self.assertIs(invert_tree(root), root)
        self.assertEqual(level_order_values(root), [4, 7, 2, 9, 6, 3, 1])

    def test_empty_tree(self):
        self.assertIsNone(invert_tree(None))

    def test_single_node(self):
        root = build_tree([5])
        invert_tree(root)
        self.assertEqual(level_order_values(root), [5])

    def test_one_sided_tree(self):
        root = build_tree([1, 2])
        invert_tree(root)
        self.assertEqual(level_order_values(root), [1, None, 2])


if __name__ == "__main__":
    unittest.main()
