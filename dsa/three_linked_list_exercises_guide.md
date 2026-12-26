# Three Linked List DSA Exercises

This set builds on the linked-list reversal exercise and introduces two-pointer
traversal, cycle detection, and digit-by-digit arithmetic.

## 1. Middle of the Linked List

File: `middle_of_linked_list.py`

Use a slow pointer that moves one node at a time and a fast pointer that
moves two nodes at a time. When the fast pointer reaches the end, the slow
pointer is at the middle. For an even-length list, this returns the second
middle node.

Run:

```bash
python dsa/middle_of_linked_list.py
python -m unittest dsa.test_middle_of_linked_list -v
```

Time: O(n). Auxiliary space: O(1).

## 2. Linked List Cycle

File: `linked_list_cycle.py`

Use Floyd's cycle detection algorithm. If a cycle exists, the fast pointer
eventually catches the slow pointer. If the fast pointer reaches the end,
there is no cycle.

Run:

```bash
python dsa/linked_list_cycle.py
python -m unittest dsa.test_linked_list_cycle -v
```

Time: O(n). Auxiliary space: O(1).

## 3. Add Two Numbers

File: `add_two_numbers_linked_list.py`

Each linked list stores a number in reverse digit order. Add corresponding
digits, carry values greater than nine to the next position, and create
the result as a new linked list. The input lists may have different lengths.

Run:

```bash
python dsa/add_two_numbers_linked_list.py
python -m unittest dsa.test_add_two_numbers_linked_list -v
```

Time: O(max(n, m)). Space: O(max(n, m)) for the result list.

## Run all three test modules

From the repository root:

```bash
python -m unittest dsa.test_middle_of_linked_list dsa.test_linked_list_cycle dsa.test_add_two_numbers_linked_list -v
```

All implementations use only the Python standard library.
