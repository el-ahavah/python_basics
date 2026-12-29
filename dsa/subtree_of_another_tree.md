# Subtree of Another Tree

A candidate is a subtree only when both its values and its complete structure match a subtree rooted in the host tree. `same_tree` checks one candidate root; `is_subtree` searches each host node as a possible starting point.

Run:

```bash
python dsa/subtree_of_another_tree.py
python -m unittest dsa.test_subtree_of_another_tree -v
```

Time: O(n * m) worst case, where n and m are the host and candidate node counts. Recursive auxiliary space is O(h + k).
