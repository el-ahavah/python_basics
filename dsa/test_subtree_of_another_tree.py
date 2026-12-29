"""Tests for is_subtree."""

import unittest
from dsa.subtree_of_another_tree import TreeNode, is_subtree


class TestIsSubtree(unittest.TestCase):
    def test_matching_subtree(self):
        root = TreeNode(3, TreeNode(4, TreeNode(1), TreeNode(2)), TreeNode(5))
        candidate = TreeNode(4, TreeNode(1), TreeNode(2))
        self.assertTrue(is_subtree(root, candidate))

    def test_same_values_but_different_structure(self):
        root = TreeNode(1, TreeNode(2), TreeNode(3))
        candidate = TreeNode(1, TreeNode(2, TreeNode(3)))
        self.assertFalse(is_subtree(root, candidate))

    def test_missing_candidate(self):
        self.assertFalse(is_subtree(TreeNode(1), TreeNode(2)))

    def test_empty_candidate(self):
        self.assertTrue(is_subtree(TreeNode(1), None))

    def test_empty_host(self):
        self.assertFalse(is_subtree(None, TreeNode(1)))


if __name__ == "__main__":
    unittest.main()
