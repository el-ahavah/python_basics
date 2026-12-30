"""Tests for can_finish."""
import unittest
from dsa.course_schedule import can_finish


class TestCourseSchedule(unittest.TestCase):
    def test_possible_schedule(self):
        self.assertTrue(can_finish(2, [[1, 0]]))

    def test_cycle(self):
        self.assertFalse(can_finish(2, [[1, 0], [0, 1]]))

    def test_independent_courses(self):
        self.assertTrue(can_finish(4, []))

    def test_longer_cycle(self):
        self.assertFalse(can_finish(3, [[1, 0], [2, 1], [0, 2]]))


if __name__ == "__main__":
    unittest.main()
