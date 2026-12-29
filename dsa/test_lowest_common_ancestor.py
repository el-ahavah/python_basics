"""Tests for lowest_common_ancestor."""

import unittest
from dsa.lowest_common_ancestor import TreeNode, lowest_common_ancestor


class TestLowestCommonAncestor(unittest.TestCase):
    def setUp(self):
        self.node5 = TreeNode(5)
        self.node1 = TreeNode(1)
        self.node4 = TreeNode(4, self.node5, self.node1)
        self.node6 = TreeNode(6)
        self.root = TreeNode(3, self.node4, self.node6)

    def test_targets_in_different_branches(self):
        self.assertIs(lowest_common_ancestor(self.root, self.node5, self.node6), self.root)

    def test_one_target_is_ancestor(self):
        self.assertIs(lowest_common_ancestor(self.root, self.node4, self.node5), self.node4)

    def test_same_target(self):
        self.assertIs(lowest_common_ancestor(self.root, self.node5, self.node5), self.node5)

    def test_empty_tree(self):
        self.assertIsNone(lowest_common_ancestor(None, self.node5, self.node6))


if __name__ == "__main__":
    unittest.main()
