# Three More DSA Exercises

This set adds a hash-set sequence problem, a stack problem, and a sorting
plus two-pointer problem.

## 1. Longest Consecutive Sequence

File: `longest_consecutive_sequence.py`

Find the length of the longest run of consecutive integer values, even
when those values are scattered through the input. A set provides fast
average membership checks. The algorithm starts counting only at values
that have no predecessor, so each consecutive run is counted once.

Run:

```bash
python dsa/longest_consecutive_sequence.py
python -m unittest dsa.test_longest_consecutive_sequence -v
```

Time: O(n) average. Space: O(n).

## 2. Valid Parentheses

File: `valid_parentheses.py`

Determine whether opening and closing brackets are correctly matched and
nested. A stack remembers opening brackets. Every closing bracket must
match the most recent opening bracket. This exercise accepts only bracket
characters; any other character makes the input invalid.

Run:

```bash
python dsa/valid_parentheses.py
python -m unittest dsa.test_valid_parentheses -v
```

Time: O(n). Space: O(n) in the worst case.

## 3. 3Sum

File: `three_sum.py`

Find all unique triplets that add up to zero. First sort the values, then
fix one value and use two pointers to search the remaining range. Skipping
repeated values prevents duplicate triplets in the result.

Run:

```bash
python dsa/three_sum.py
python -m unittest dsa.test_three_sum -v
```

Time: O(n^2), including the two-pointer searches after sorting.
Space: O(n) for the sorted copy, excluding returned triplets.

## Run all three test modules

From the repository root:

```bash
python -m unittest dsa.test_longest_consecutive_sequence dsa.test_valid_parentheses dsa.test_three_sum -v
```

All solutions use only the Python standard library.
