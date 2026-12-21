"""Unit tests for the Two Sum exercise."""

import unittest

from dsa.two_sum import two_sum


class TestTwoSum(unittest.TestCase):
    """Test Two Sum with typical and boundary inputs."""

    def test_pair_at_start(self):
        self.assertEqual(two_sum([2, 7, 11, 15], 9), [0, 1])

    def test_pair_not_adjacent(self):
        self.assertEqual(two_sum([3, 2, 4], 6), [1, 2])

    def test_duplicate_values_at_different_indices(self):
        self.assertEqual(two_sum([3, 3], 6), [0, 1])

    def test_negative_numbers(self):
        self.assertEqual(two_sum([-3, 4, 3, 90], 0), [0, 2])

    def test_zero_values(self):
        self.assertEqual(two_sum([0, 4, 3, 0], 0), [0, 3])

    def test_no_solution_returns_empty_list(self):
        self.assertEqual(two_sum([1, 2, 3], 10), [])

    def test_empty_list(self):
        self.assertEqual(two_sum([], 5), [])


if __name__ == "__main__":
    unittest.main()
