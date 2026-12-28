# Three Binary Tree DSA Exercises

This collection introduces breadth-first traversal, recursive tree-height
analysis, and root-to-leaf path reasoning.

## 1. Binary Tree Level Order Traversal

File: `binary_tree_level_order_traversal.py`

Visit the tree one level at a time, from left to right. A queue stores the
nodes waiting to be visited. At the start of each loop, the queue length
tells us how many nodes belong to the current level.

Run:

```bash
python dsa/binary_tree_level_order_traversal.py
python -m unittest dsa.test_binary_tree_level_order_traversal -v
```

Time: O(n). Space: O(n) for the queue and result.

## 2. Balanced Binary Tree

File: `balanced_binary_tree.py`

A tree is height-balanced when, at every node, the heights of its left and
right subtrees differ by at most one. The recursive helper calculates
heights from the leaves upward. It returns -1 immediately when it finds an
unbalanced subtree, avoiding repeated height calculations.

Run:

```bash
python dsa/balanced_binary_tree.py
python -m unittest dsa.test_balanced_binary_tree -v
```

Time: O(n). Auxiliary space: O(h) for recursion, where h is tree height.

## 3. Path Sum

File: `path_sum.py`

Determine whether a root-to-leaf path adds up to a target. Subtract each
visited node's value from the remaining target. A successful path must end
at a leaf with exactly zero remaining.

Run:

```bash
python dsa/path_sum.py
python -m unittest dsa.test_path_sum -v
```

Time: O(n) in the worst case. Auxiliary space: O(h) for recursion.

## Run all three test modules

From the repository root:

```bash
python -m unittest dsa.test_binary_tree_level_order_traversal dsa.test_balanced_binary_tree dsa.test_path_sum -v
```

All three solutions use only the Python standard library.
