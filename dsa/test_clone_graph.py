"""Tests for clone_graph."""
import unittest
from dsa.clone_graph import Node, clone_graph


class TestCloneGraph(unittest.TestCase):
    def test_deep_copy_preserves_edges(self):
        first, second, third = Node(1), Node(2), Node(3)
        first.neighbors = [second, third]
        second.neighbors = [first, third]
        third.neighbors = [first, second]
        copied = clone_graph(first)
        self.assertIsNot(copied, first)
        self.assertEqual(copied.value, 1)
        self.assertEqual([n.value for n in copied.neighbors], [2, 3])
        self.assertIsNot(copied.neighbors[0], second)

    def test_none(self):
        self.assertIsNone(clone_graph(None))

    def test_single_node(self):
        original = Node(9)
        copied = clone_graph(original)
        self.assertEqual(copied.value, 9)
        self.assertEqual(copied.neighbors, [])


if __name__ == "__main__":
    unittest.main()
