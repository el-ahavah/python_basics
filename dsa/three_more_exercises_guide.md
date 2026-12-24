# Three Additional DSA Exercises

This set introduces prefix/suffix products, a two-pointer area problem, and
a simple dynamic programming recurrence.

## 1. Product of Array Except Self

File: `product_of_array_except_self.py`

For each index, calculate the product of all values except the value at
that index. The implementation does not use division. It first stores the
product of all values to the left, then multiplies by the product of all
values to the right.

Run:

```bash
python dsa/product_of_array_except_self.py
python -m unittest dsa.test_product_of_array_except_self -v
```

Time: O(n). Auxiliary space: O(1), excluding the output list.

## 2. Container With Most Water

File: `container_with_most_water.py`

Choose two vertical lines that, together with the x-axis, hold the greatest
area of water. Start with the outermost lines. After calculating the area,
move the pointer at the shorter line inward: the shorter line is the limit
on the current area, and moving the taller line cannot improve that limit.

Run:

```bash
python dsa/container_with_most_water.py
python -m unittest dsa.test_container_with_most_water -v
```

Time: O(n). Auxiliary space: O(1).

## 3. Climbing Stairs

File: `climbing_stairs.py`

You can take one or two steps at a time. To reach step n, the last move
must have come from step n-1 or n-2. Therefore:

`ways(n) = ways(n - 1) + ways(n - 2)`

The implementation keeps only the two previous results rather than
building a full list. Zero steps has one valid arrangement: take no steps.
Negative step counts raise ValueError.

Run:

```bash
python dsa/climbing_stairs.py
python -m unittest dsa.test_climbing_stairs -v
```

Time: O(n). Auxiliary space: O(1).

## Run all three test modules

From the repository root:

```bash
python -m unittest dsa.test_product_of_array_except_self dsa.test_container_with_most_water dsa.test_climbing_stairs -v
```

All three solutions use only the Python standard library.
