# Cheapest Flights Within K Stops

Find the cheapest route from src to dst using at most k intermediate stops. Each flight is [from, to, price].

## Key idea
At most k stops permits at most k + 1 flight edges. Use a copy of the previous distance array for each relaxation round so one round cannot chain multiple new flights.

## Steps
1. Initialize every city to infinity and src to zero.
2. Repeat k + 1 rounds.
3. Copy the current distances.
4. Relax each flight using only the previous-round distances.
5. Return the destination price, or -1 if unreachable.

## Complexity
Time O((k + 1) * E); space O(V).

Test direct flights with zero stops, routes exceeding the limit, unreachable destinations, and src equal to dst.
Run: python -m unittest test_cheapest_flights_within_k_stops.py
