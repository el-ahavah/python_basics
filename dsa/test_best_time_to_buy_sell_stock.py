"""Tests for best_time_to_buy_sell_stock."""

import unittest
from dsa.best_time_to_buy_sell_stock import max_profit


class TestMaxProfit(unittest.TestCase):
    def test_profitable_transaction(self):
        self.assertEqual(max_profit([7, 1, 5, 3, 6, 4]), 5)

    def test_no_profit_possible(self):
        self.assertEqual(max_profit([7, 6, 4, 3, 1]), 0)

    def test_short_inputs(self):
        self.assertEqual(max_profit([]), 0)
        self.assertEqual(max_profit([5]), 0)

    def test_best_profit_at_end(self):
        self.assertEqual(max_profit([5, 4, 3, 10]), 7)


if __name__ == "__main__":
    unittest.main()
