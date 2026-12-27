"""Tests for max_depth."""

import unittest
from dsa.maximum_depth_binary_tree import TreeNode, max_depth


class TestMaxDepth(unittest.TestCase):
    def test_balanced_tree(self):
        root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
        self.assertEqual(max_depth(root), 3)

    def test_empty_tree(self):
        self.assertEqual(max_depth(None), 0)

    def test_single_node(self):
        self.assertEqual(max_depth(TreeNode(1)), 1)

    def test_skewed_tree(self):
        root = TreeNode(1, TreeNode(2, TreeNode(3)))
        self.assertEqual(max_depth(root), 3)


if __name__ == "__main__":
    unittest.main()
