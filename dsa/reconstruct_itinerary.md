# Reconstruct Itinerary

Use every airline ticket exactly once to build a route beginning at JFK. If multiple routes are valid, return the lexicographically smallest.

## Key idea: Hierholzer's algorithm
This is a directed Eulerian-path problem. Consume outgoing tickets and add an airport to the final route only after it has no unused outgoing tickets.

## Steps
1. Build an adjacency list from origin to destinations.
2. Sort destination lists in reverse lexical order.
3. Start a stack at JFK.
4. Consume the smallest available destination and push it.
5. When no outgoing ticket remains, pop the airport into the route.
6. Reverse the completed route.

## Complexity
Time O(E log E); space O(E). Duplicate tickets are distinct edges.
Run: python -m unittest test_reconstruct_itinerary.py
