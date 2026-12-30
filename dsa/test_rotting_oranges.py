"""Tests for oranges_rotting."""
import unittest
from dsa.rotting_oranges import oranges_rotting


class TestRottingOranges(unittest.TestCase):
    def test_all_reachable(self):
        grid = [[2, 1, 1], [1, 1, 0], [0, 1, 1]]
        self.assertEqual(oranges_rotting(grid), 4)

    def test_unreachable_fresh_orange(self):
        self.assertEqual(oranges_rotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]), -1)

    def test_no_fresh_oranges(self):
        self.assertEqual(oranges_rotting([[0, 2]]), 0)

    def test_empty_grid(self):
        self.assertEqual(oranges_rotting([]), 0)


if __name__ == "__main__":
    unittest.main()
