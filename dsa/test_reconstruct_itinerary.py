import unittest
from reconstruct_itinerary import find_itinerary

class ReconstructItineraryTests(unittest.TestCase):
    def test_standard_route(self):
        tickets = [["MUC", "LHR"], ["JFK", "MUC"], ["SFO", "SJC"], ["LHR", "SFO"]]
        self.assertEqual(find_itinerary(tickets), ["JFK", "MUC", "LHR", "SFO", "SJC"])
    def test_lexicographically_smallest_route(self):
        tickets = [["JFK", "SFO"], ["JFK", "ATL"], ["SFO", "ATL"], ["ATL", "JFK"], ["ATL", "SFO"]]
        self.assertEqual(find_itinerary(tickets), ["JFK", "ATL", "JFK", "SFO", "ATL", "SFO"])
    def test_repeated_tickets(self):
        tickets = [["JFK", "A"], ["A", "JFK"], ["JFK", "A"]]
        self.assertEqual(find_itinerary(tickets), ["JFK", "A", "JFK", "A"])
    def test_no_tickets(self):
        self.assertEqual(find_itinerary([]), ["JFK"])

if __name__ == "__main__":
    unittest.main()
