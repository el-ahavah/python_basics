# Lowest Common Ancestor of a Binary Tree

Find the lowest node that has both target nodes as descendants (a node may be its own descendant for this problem). The recursive algorithm returns a target when it reaches it, then combines left and right results. If both sides return a node, the current node is the answer.

Run:

```bash
python dsa/lowest_common_ancestor.py
python -m unittest dsa.test_lowest_common_ancestor -v
```

Time: O(n). Auxiliary space: O(h), where h is tree height. The implementation assumes both target nodes exist in the tree.
