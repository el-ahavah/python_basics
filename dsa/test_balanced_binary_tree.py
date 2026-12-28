"""Tests for is_balanced."""

import unittest
from dsa.balanced_binary_tree import TreeNode, is_balanced


class TestIsBalanced(unittest.TestCase):
    def test_balanced_tree(self):
        root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
        self.assertTrue(is_balanced(root))

    def test_unbalanced_tree(self):
        root = TreeNode(1, TreeNode(2, TreeNode(3)))
        self.assertFalse(is_balanced(root))

    def test_empty_and_single_node(self):
        self.assertTrue(is_balanced(None))
        self.assertTrue(is_balanced(TreeNode(1)))

    def test_difference_of_one_is_balanced(self):
        root = TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3))
        self.assertTrue(is_balanced(root))


if __name__ == "__main__":
    unittest.main()
