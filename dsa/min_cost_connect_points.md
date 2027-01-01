# Minimum Cost to Connect Points

Connect every point with minimum total Manhattan distance. The distance between (x1, y1) and (x2, y2) is abs(x1-x2) + abs(y1-y2).

## Key idea: Prim's minimum spanning tree
Grow a connected set one point at a time, always selecting the unvisited point with the cheapest known connection to the existing tree.

## Steps
1. Start from point zero with cost zero.
2. Select the unvisited point with the smallest connection cost.
3. Add its cost to the total and mark it visited.
4. Update all remaining points using Manhattan distance.
5. Continue until every point is included.

## Complexity
Time O(V^2); space O(V). Empty and single-point inputs cost zero.
Run: python -m unittest test_min_cost_connect_points.py
