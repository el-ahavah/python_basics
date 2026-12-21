# Two Sum

## Problem

Given a list of integers and a target number, return the indices of two different elements whose values add up to the target.

Examples:

- `two_sum([2, 7, 11, 15], 9)` returns `[0, 1]`.
- `two_sum([3, 2, 4], 6)` returns `[1, 2]`.
- `two_sum([3, 3], 6)` returns `[0, 1]`.

The function returns an empty list if no pair is found. It never uses one element twice.

## Approach: Hash Map

Instead of checking every possible pair with nested loops, use a dictionary named `seen`.

For each number:

1. Calculate the complement: `target - number`.
2. Check whether that complement is already in `seen`.
3. If it is, return the stored index and the current index.
4. Otherwise, store the current number and its index.

**Important:** Check for the complement before storing the current number. This prevents an element from being paired with itself.

## Walkthrough

For `numbers = [2, 7, 11, 15]` and `target = 9`:

| Current number | Complement | Dictionary before check | Action |
|---:|---:|---|---|
| 2 | 7 | `{}` | 7 is absent; store `{2: 0}` |
| 7 | 2 | `{2: 0}` | 2 exists; return `[0, 1]` |

## Run the solution

From the repository root:

```bash
python dsa/two_sum.py
```

## Run the tests

```bash
python -m unittest dsa.test_two_sum -v
```

Tests cover ordinary pairs, non-adjacent values, repeated values, negative numbers, zero, empty input, and no solution.

## Complexity

Let `n` be the number of elements.

- **Time:** O(n) average. Each element is visited once, and dictionary lookup/insertion take O(1) average time.
- **Space:** O(n) worst case. The dictionary may store every element.

The hash-map approach improves on the straightforward nested-loop approach, which takes O(n²) time.
