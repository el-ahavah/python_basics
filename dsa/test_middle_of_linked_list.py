"""Tests for middle_node."""

import unittest
from dsa.middle_of_linked_list import build_linked_list, middle_node


class TestMiddleNode(unittest.TestCase):
    def test_odd_number_of_nodes(self):
        middle = middle_node(build_linked_list([1, 2, 3, 4, 5]))
        self.assertEqual(middle.value, 3)

    def test_even_number_of_nodes_returns_second_middle(self):
        middle = middle_node(build_linked_list([1, 2, 3, 4, 5, 6]))
        self.assertEqual(middle.value, 4)

    def test_empty_and_single_node(self):
        self.assertIsNone(middle_node(None))
        self.assertEqual(middle_node(build_linked_list([9])).value, 9)


if __name__ == "__main__":
    unittest.main()
