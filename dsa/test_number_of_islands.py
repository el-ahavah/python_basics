"""Tests for num_islands."""
import unittest
from dsa.number_of_islands import num_islands


class TestNumberOfIslands(unittest.TestCase):
    def test_several_islands(self):
        grid = [["1", "1", "0"], ["0", "1", "0"], ["1", "0", "1"]]
        self.assertEqual(num_islands(grid), 3)

    def test_all_water(self):
        self.assertEqual(num_islands([["0", "0"], ["0", "0"]]), 0)

    def test_all_land(self):
        self.assertEqual(num_islands([["1", "1"], ["1", "1"]]), 1)

    def test_empty_grid(self):
        self.assertEqual(num_islands([]), 0)


if __name__ == "__main__":
    unittest.main()
