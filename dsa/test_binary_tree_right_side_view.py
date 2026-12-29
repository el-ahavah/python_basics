"""Tests for right_side_view."""

import unittest
from dsa.binary_tree_right_side_view import TreeNode, right_side_view


class TestRightSideView(unittest.TestCase):
    def test_rightmost_values(self):
        root = TreeNode(1, TreeNode(2, None, TreeNode(5)), TreeNode(3, None, TreeNode(4)))
        self.assertEqual(right_side_view(root), [1, 3, 4])

    def test_left_only_tree(self):
        root = TreeNode(1, TreeNode(2, TreeNode(3)))
        self.assertEqual(right_side_view(root), [1, 2, 3])

    def test_single_node(self):
        self.assertEqual(right_side_view(TreeNode(7)), [7])

    def test_empty_tree(self):
        self.assertEqual(right_side_view(None), [])


if __name__ == "__main__":
    unittest.main()
