# Binary Tree Right Side View

Visit right children before left children. The first node reached at each depth is the node visible from the right. The result list length identifies whether a depth has already been recorded.

Run:

```bash
python dsa/binary_tree_right_side_view.py
python -m unittest dsa.test_binary_tree_right_side_view -v
```

Time: O(n), since every node is visited once. Auxiliary space: O(h) for recursion, where h is tree height.
