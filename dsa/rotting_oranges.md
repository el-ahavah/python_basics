# Rotting Oranges

Start a multi-source breadth-first search from every initially rotten orange. Each BFS layer represents one minute. Fresh oranges that cannot be reached remain fresh, so the result is -1.

Run:
```bash
python dsa/rotting_oranges.py
python -m unittest dsa.test_rotting_oranges -v
```

Time: O(rows × columns). Space: O(rows × columns) for the queue in the worst case.

Note: the function mutates the supplied grid as oranges become rotten.
