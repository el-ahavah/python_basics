"""Tests for climb_stairs."""

import unittest
from dsa.climbing_stairs import climb_stairs


class TestClimbStairs(unittest.TestCase):
    def test_small_staircases(self):
        self.assertEqual(climb_stairs(1), 1)
        self.assertEqual(climb_stairs(2), 2)
        self.assertEqual(climb_stairs(3), 3)

    def test_larger_staircases(self):
        self.assertEqual(climb_stairs(5), 8)
        self.assertEqual(climb_stairs(10), 89)

    def test_zero_steps(self):
        self.assertEqual(climb_stairs(0), 1)

    def test_negative_steps_raise_error(self):
        with self.assertRaises(ValueError):
            climb_stairs(-1)


if __name__ == "__main__":
    unittest.main()
