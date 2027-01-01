import unittest

from cheapest_flights_within_k_stops import find_cheapest_price


class CheapestFlightsTests(unittest.TestCase):
    def test_uses_cheaper_route_within_stop_limit(self):
        self.assertEqual(find_cheapest_price(3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 1), 200)

    def test_rejects_route_exceeding_stop_limit(self):
        flights = [[0, 1, 100], [1, 2, 100], [2, 3, 100], [0, 3, 500]]
        self.assertEqual(find_cheapest_price(4, flights, 0, 3, 1), 500)

    def test_unreachable_destination(self):
        self.assertEqual(find_cheapest_price(3, [[0, 1, 50]], 0, 2, 1), -1)

    def test_zero_stops_allows_one_flight(self):
        self.assertEqual(find_cheapest_price(3, [[0, 1, 80], [0, 2, 20], [2, 1, 20]], 0, 1, 0), 80)

    def test_source_equals_destination(self):
        self.assertEqual(find_cheapest_price(2, [[0, 1, 10]], 0, 0, 2), 0)


if __name__ == "__main__":
    unittest.main()
