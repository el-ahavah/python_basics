"""Tests for add_two_numbers."""

import unittest
from dsa.add_two_numbers_linked_list import (
    add_two_numbers,
    build_linked_list,
    linked_list_to_list,
)


class TestAddTwoNumbers(unittest.TestCase):
    def test_standard_addition(self):
        first = build_linked_list([2, 4, 3])
        second = build_linked_list([5, 6, 4])
        result = add_two_numbers(first, second)
        self.assertEqual(linked_list_to_list(result), [7, 0, 8])

    def test_carry_creates_extra_digit(self):
        result = add_two_numbers(build_linked_list([9, 9]), build_linked_list([1]))
        self.assertEqual(linked_list_to_list(result), [0, 0, 1])

    def test_different_lengths(self):
        result = add_two_numbers(build_linked_list([0]), build_linked_list([1, 2, 3]))
        self.assertEqual(linked_list_to_list(result), [1, 2, 3])

    def test_zero_values(self):
        result = add_two_numbers(build_linked_list([0]), build_linked_list([0]))
        self.assertEqual(linked_list_to_list(result), [0])


if __name__ == "__main__":
    unittest.main()
