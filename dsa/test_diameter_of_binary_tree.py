"""Tests for diameter_of_binary_tree."""

import unittest
from dsa.diameter_of_binary_tree import TreeNode, diameter_of_binary_tree


class TestDiameterOfBinaryTree(unittest.TestCase):
    def test_longest_path_through_root(self):
        root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
        self.assertEqual(diameter_of_binary_tree(root), 3)

    def test_longest_path_not_through_root(self):
        root = TreeNode(1, TreeNode(2, TreeNode(4, TreeNode(6))), TreeNode(3, None, TreeNode(5, None, TreeNode(7))))
        self.assertEqual(diameter_of_binary_tree(root), 6)

    def test_single_node(self):
        self.assertEqual(diameter_of_binary_tree(TreeNode(1)), 0)

    def test_empty_tree(self):
        self.assertEqual(diameter_of_binary_tree(None), 0)


if __name__ == "__main__":
    unittest.main()
