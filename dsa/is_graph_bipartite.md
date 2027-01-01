# Is Graph Bipartite?

Determine whether an undirected graph can be divided into two groups so every edge connects different groups.

## Key idea: BFS two-coloring
Use 1 and -1 as the two colors, with zero meaning unvisited. Adjacent vertices must have opposite colors.

## Steps
1. Start BFS from every uncolored vertex to handle disconnected components.
2. Color its starting vertex 1.
3. Assign each uncolored neighbor the opposite color.
4. If an edge connects equal colors, return False.
5. If all components are processed without conflict, return True.

## Complexity
Time O(V + E); space O(V).

Test odd/even cycles, disconnected graphs, isolated vertices, and self-loops.
Run: python -m unittest test_is_graph_bipartite.py
