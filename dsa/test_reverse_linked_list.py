"""Tests for reverse_list and linked-list helper functions."""

import unittest

from dsa.reverse_linked_list import (
    build_linked_list,
    linked_list_to_list,
    reverse_list,
)


class TestReverseLinkedList(unittest.TestCase):
    def test_reverses_multiple_nodes(self):
        head = build_linked_list([1, 2, 3, 4, 5])
        reversed_head = reverse_list(head)
        self.assertEqual(linked_list_to_list(reversed_head), [5, 4, 3, 2, 1])

    def test_empty_list(self):
        self.assertIsNone(reverse_list(None))

    def test_single_node(self):
        head = build_linked_list([7])
        reversed_head = reverse_list(head)
        self.assertEqual(linked_list_to_list(reversed_head), [7])

    def test_two_nodes(self):
        head = build_linked_list([1, 2])
        reversed_head = reverse_list(head)
        self.assertEqual(linked_list_to_list(reversed_head), [2, 1])

    def test_original_nodes_are_relinked(self):
        first = build_linked_list([1, 2, 3])
        second = reverse_list(first)
        self.assertEqual(linked_list_to_list(second), [3, 2, 1])


if __name__ == "__main__":
    unittest.main()
