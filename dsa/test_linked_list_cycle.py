"""Tests for has_cycle."""

import unittest
from dsa.linked_list_cycle import ListNode, build_linked_list, has_cycle


class TestHasCycle(unittest.TestCase):
    def test_ordinary_list_has_no_cycle(self):
        self.assertFalse(has_cycle(build_linked_list([1, 2, 3, 4])))

    def test_cycle_to_middle_node(self):
        head = build_linked_list([3, 2, 0, -4])
        tail = head
        while tail.next is not None:
            tail = tail.next
        tail.next = head.next
        self.assertTrue(has_cycle(head))

    def test_self_cycle(self):
        node = ListNode(1)
        node.next = node
        self.assertTrue(has_cycle(node))

    def test_empty_and_single_node_without_cycle(self):
        self.assertFalse(has_cycle(None))
        self.assertFalse(has_cycle(ListNode(5)))


if __name__ == "__main__":
    unittest.main()
