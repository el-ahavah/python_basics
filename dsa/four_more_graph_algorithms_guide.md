# Four More Graph Algorithm Patterns

## 1. Cheapest Flights Within K Stops — bounded relaxation
A Bellman-Ford-style process handles a maximum number of edges. A copied distance array prevents one round from using multiple new edges.

## 2. Minimum Cost to Connect Points — minimum spanning tree
Prim's algorithm connects all points at minimum total Manhattan distance by repeatedly choosing the cheapest edge crossing from visited to unvisited vertices.

## 3. Is Graph Bipartite — BFS two-coloring
BFS assigns alternating colors. Start a traversal from every uncolored vertex because the graph may be disconnected.

## 4. Reconstruct Itinerary — Eulerian path
Hierholzer's algorithm consumes every directed ticket exactly once. Add vertices to the answer during backtracking; sort destinations to obtain lexical order.

## Choosing the right technique
- Limited number of edges: bounded Bellman-Ford.
- Connect all vertices at minimum cost: minimum spanning tree.
- Divide vertices into two non-adjacent groups: bipartite coloring.
- Use every directed edge exactly once: Eulerian path.

## Complexity

| Problem | Technique | Time | Extra space |
|---|---|---:|---:|
| Cheapest Flights | Bounded relaxation | O(kE) | O(V) |
| Connect Points | Prim | O(V^2) | O(V) |
| Bipartite Graph | BFS coloring | O(V + E) | O(V) |
| Itinerary | Hierholzer and sorting | O(E log E) | O(E) |

## Check your understanding
Explain why the flight algorithm needs a snapshot, why Prim chooses a minimum crossing edge, why disconnected graphs need multiple BFS starts, and why itinerary vertices are appended after outgoing edges are exhausted.
