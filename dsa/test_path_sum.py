"""Tests for has_path_sum."""

import unittest
from dsa.path_sum import TreeNode, has_path_sum


class TestHasPathSum(unittest.TestCase):
    def make_example_tree(self):
        return TreeNode(
            5,
            TreeNode(4, TreeNode(11, TreeNode(7), TreeNode(2))),
            TreeNode(8, TreeNode(13), TreeNode(4, None, TreeNode(1))),
        )

    def test_existing_root_to_leaf_sum(self):
        self.assertTrue(has_path_sum(self.make_example_tree(), 22))

    def test_missing_sum(self):
        self.assertFalse(has_path_sum(self.make_example_tree(), 100))

    def test_empty_tree(self):
        self.assertFalse(has_path_sum(None, 0))

    def test_single_node_leaf(self):
        self.assertTrue(has_path_sum(TreeNode(5), 5))
        self.assertFalse(has_path_sum(TreeNode(5), 4))

    def test_negative_values(self):
        root = TreeNode(-2, None, TreeNode(-3))
        self.assertTrue(has_path_sum(root, -5))


if __name__ == "__main__":
    unittest.main()
