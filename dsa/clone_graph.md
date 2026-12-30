# Clone Graph

Use a dictionary from each original node object to its copied node. Traverse the graph with a stack, creating each copy once and connecting copied neighbors. The map prevents cycles from causing infinite traversal.

Run:
```bash
python dsa/clone_graph.py
python -m unittest dsa.test_clone_graph -v
```

Time: O(V + E). Space: O(V) for the node-copy map and traversal stack.
