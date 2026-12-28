"""Tests for level_order."""

import unittest
from dsa.binary_tree_level_order_traversal import TreeNode, level_order


class TestLevelOrder(unittest.TestCase):
    def test_multiple_levels(self):
        root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
        self.assertEqual(level_order(root), [[3], [9, 20], [15, 7]])

    def test_empty_tree(self):
        self.assertEqual(level_order(None), [])

    def test_single_node(self):
        self.assertEqual(level_order(TreeNode(1)), [[1]])

    def test_one_sided_tree(self):
        root = TreeNode(1, TreeNode(2, TreeNode(3)))
        self.assertEqual(level_order(root), [[1], [2], [3]])


if __name__ == "__main__":
    unittest.main()
