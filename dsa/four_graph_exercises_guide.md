# Four Graph DSA Exercises

This collection introduces graph traversal, graph copying, topological sorting, and multi-source breadth-first search.

## 1. Number of Islands
Count connected groups of land in a grid using depth-first search.
- Solution: `number_of_islands.py`
- Tests: `test_number_of_islands.py`
- Complexity: O(rows × columns) time and space.

## 2. Clone Graph
Create a deep copy of a connected undirected graph. A dictionary ensures each original node is copied once and handles cycles.
- Solution: `clone_graph.py`
- Tests: `test_clone_graph.py`
- Complexity: O(V + E) time and O(V) auxiliary space.

## 3. Course Schedule
Use Kahn's topological-sort algorithm to determine whether prerequisites contain a cycle.
- Solution: `course_schedule.py`
- Tests: `test_course_schedule.py`
- Complexity: O(V + E) time and space.

## 4. Rotting Oranges
Use multi-source BFS, starting from every rotten orange. Each BFS layer represents one minute.
- Solution: `rotting_oranges.py`
- Tests: `test_rotting_oranges.py`
- Complexity: O(rows × columns) time and space.

## Run the tests

From the repository root:
```bash
python -m unittest dsa.test_number_of_islands dsa.test_clone_graph dsa.test_course_schedule dsa.test_rotting_oranges -v
```

All four solutions use only the Python standard library. The rotting-oranges function intentionally mutates its input grid during simulation.
