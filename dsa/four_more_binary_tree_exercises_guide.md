# Four More Binary Tree DSA Exercises

This set practises ancestor search, structural matching, depth-first traversal order, and post-order height calculations.

## 1. Lowest Common Ancestor
File: `lowest_common_ancestor.py`

The recursive solution searches both subtrees. If each side finds one target, the current node is their lowest common ancestor. This implementation assumes both target nodes exist.

Run:
```bash
python dsa/lowest_common_ancestor.py
python -m unittest dsa.test_lowest_common_ancestor -v
```
Time: O(n). Auxiliary recursion space: O(h).

## 2. Subtree of Another Tree
File: `subtree_of_another_tree.py`

Check each node in the host tree as a possible subtree root. The helper compares both node values and child structure.

Run:
```bash
python dsa/subtree_of_another_tree.py
python -m unittest dsa.test_subtree_of_another_tree -v
```
Worst-case time: O(n * m). Recursive auxiliary space: O(h + k).

## 3. Binary Tree Right Side View
File: `binary_tree_right_side_view.py`

Visit right children before left children. The first node encountered at each depth is visible from the right.

Run:
```bash
python dsa/binary_tree_right_side_view.py
python -m unittest dsa.test_binary_tree_right_side_view -v
```
Time: O(n). Auxiliary recursion space: O(h).

## 4. Diameter of a Binary Tree
File: `diameter_of_binary_tree.py`

A post-order traversal calculates subtree heights and updates the longest path. The diameter is measured in edges, not nodes.

Run:
```bash
python dsa/diameter_of_binary_tree.py
python -m unittest dsa.test_diameter_of_binary_tree -v
```
Time: O(n). Auxiliary recursion space: O(h).

## Run all four test modules

From the repository root:
```bash
python -m unittest dsa.test_lowest_common_ancestor dsa.test_subtree_of_another_tree dsa.test_binary_tree_right_side_view dsa.test_diameter_of_binary_tree -v
```

All implementations use only the Python standard library.
