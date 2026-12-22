"""Tests for move_zeroes."""

import unittest
from dsa.move_zeroes import move_zeroes


class TestMoveZeroes(unittest.TestCase):
    def test_moves_zeroes_to_end(self):
        numbers = [0, 1, 0, 3, 12]
        move_zeroes(numbers)
        self.assertEqual(numbers, [1, 3, 12, 0, 0])

    def test_preserves_nonzero_order(self):
        numbers = [4, 0, 5, 0, 6]
        move_zeroes(numbers)
        self.assertEqual(numbers, [4, 5, 6, 0, 0])

    def test_no_zeroes(self):
        numbers = [1, 2, 3]
        move_zeroes(numbers)
        self.assertEqual(numbers, [1, 2, 3])

    def test_all_zeroes_and_empty_list(self):
        numbers = [0, 0]
        move_zeroes(numbers)
        self.assertEqual(numbers, [0, 0])
        empty = []
        move_zeroes(empty)
        self.assertEqual(empty, [])


if __name__ == "__main__":
    unittest.main()
