import unittest
from min_cost_connect_points import min_cost_connect_points

class MinCostConnectPointsTests(unittest.TestCase):
    def test_standard_example(self):
        self.assertEqual(min_cost_connect_points([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]), 20)
    def test_single_point(self):
        self.assertEqual(min_cost_connect_points([[4, 7]]), 0)
    def test_empty_input(self):
        self.assertEqual(min_cost_connect_points([]), 0)
    def test_two_points(self):
        self.assertEqual(min_cost_connect_points([[0, 0], [3, 4]]), 7)
    def test_negative_coordinates(self):
        self.assertEqual(min_cost_connect_points([[-1, -2], [2, 2]]), 7)

if __name__ == "__main__":
    unittest.main()
