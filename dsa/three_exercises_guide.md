# Three Additional DSA Exercises

These exercises practise merging sorted data, bitwise operations, and
candidate elimination.

## 1. Merge Two Sorted Arrays

File: `merge_sorted_arrays.py`

Merge two ascending sorted lists into a new sorted list. Two indices track
the current position in each list; the smaller value is appended each time.
Any remaining values are appended after one input is exhausted.

Run:

```bash
python dsa/merge_sorted_arrays.py
python -m unittest dsa.test_merge_sorted_arrays -v
```

Complexity: O(n + m) time and O(n + m) space for the returned list.

## 2. Single Number

File: `single_number.py`

Every value is assumed to appear exactly twice except one value. XOR is
useful because a value XORed with itself becomes zero, and zero XORed with
a value gives that value. The solution uses a constant-size accumulator.

Run:

```bash
python dsa/single_number.py
python -m unittest dsa.test_single_number -v
```

Complexity: O(n) time and O(1) auxiliary space.

## 3. Majority Element

File: `majority_element.py`

Find a value that occurs more than half the time. Boyer-Moore voting tracks
a candidate and a vote balance. A second pass is necessary to verify the
candidate because the exercise does not guarantee that a majority exists.

Run:

```bash
python dsa/majority_element.py
python -m unittest dsa.test_majority_element -v
```

Complexity: O(n) time and O(1) auxiliary space.

## Run all three test modules

From the repository root:

```bash
python -m unittest dsa.test_merge_sorted_arrays dsa.test_single_number dsa.test_majority_element -v
```

The tests cover ordinary examples, empty inputs, duplicate values,
negative values, and other edge cases where applicable. All implementations
use only the Python standard library.
