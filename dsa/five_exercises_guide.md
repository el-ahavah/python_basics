# Five Additional DSA Exercises

These exercises extend the practice collection with two-pointer techniques,
binary search, dynamic programming-style iteration, and in-place array updates.

## 1. Valid Palindrome

File: `valid_palindrome.py`

Check whether text is a palindrome after ignoring case and non-alphanumeric
characters. Uses two pointers that move toward the centre.

Run:

```bash
python dsa/valid_palindrome.py
python -m unittest dsa.test_valid_palindrome -v
```

Complexity: O(n) time and O(1) auxiliary space.

## 2. Binary Search

File: `binary_search.py`

Find a target in a list sorted in ascending order. Returns its index or -1.
The sorted-input requirement is important: binary search is not correct on
an arbitrary unsorted list.

Run:

```bash
python dsa/binary_search.py
python -m unittest dsa.test_binary_search -v
```

Complexity: O(log n) time and O(1) auxiliary space.

## 3. Maximum Subarray

File: `maximum_subarray.py`

Find the largest sum of a non-empty contiguous section of a list. Uses
Kadane's algorithm: at each position, either start a new subarray or extend
the current one. An empty list raises ValueError.

Run:

```bash
python dsa/maximum_subarray.py
python -m unittest dsa.test_maximum_subarray -v
```

Complexity: O(n) time and O(1) auxiliary space.

## 4. Best Time to Buy and Sell Stock

File: `best_time_to_buy_sell_stock.py`

Find the maximum profit from one buy followed by one later sell. Track the
lowest price seen so far and the best profit available at each day.

Run:

```bash
python dsa/best_time_to_buy_sell_stock.py
python -m unittest dsa.test_best_time_to_buy_sell_stock -v
```

Complexity: O(n) time and O(1) auxiliary space.

## 5. Move Zeroes

File: `move_zeroes.py`

Move zero values to the end of the same list, preserving the order of all
non-zero values. The function modifies the input list in place and returns
None.

Run:

```bash
python dsa/move_zeroes.py
python -m unittest dsa.test_move_zeroes -v
```

Complexity: O(n) time and O(1) auxiliary space.

## Run all five test modules

From the repository root:

```bash
python -m unittest dsa.test_valid_palindrome dsa.test_binary_search dsa.test_maximum_subarray dsa.test_best_time_to_buy_sell_stock dsa.test_move_zeroes -v
```

The tests include typical inputs and edge cases. All five solutions use
only the Python standard library.
