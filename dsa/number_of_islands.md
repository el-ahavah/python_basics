# Number of Islands

Treat each land cell as a graph vertex connected to its four adjacent land cells. Scan the grid; when an unvisited land cell is found, start a DFS and count one island.

Run:
```bash
python dsa/number_of_islands.py
python -m unittest dsa.test_number_of_islands -v
```

Time: O(rows × columns). Space: O(rows × columns) for visited cells and the explicit stack.
