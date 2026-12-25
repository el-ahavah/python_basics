# Reverse Linked List

## Problem

Given the head of a singly linked list, reverse the links and return the
new head. The reversal must happen in place rather than creating a second
linked list.

Example:

```text
Before: 1 -> 2 -> 3 -> 4 -> 5 -> None
After:  5 -> 4 -> 3 -> 2 -> 1 -> None
```

## Approach: Three Pointers

The solution uses three references:

- `previous`: the part of the list already reversed.
- `current`: the node currently being processed.
- `next_node`: temporarily saves the next node so it is not lost.

For each node:

1. Save `current.next` in `next_node`.
2. Point `current.next` back to `previous`.
3. Move `previous` to `current`.
4. Move `current` to the saved `next_node`.

When the loop finishes, `previous` is the new head.

## Run the solution

From the repository root:

```bash
python dsa/reverse_linked_list.py
```

## Run the tests

```bash
python -m unittest dsa.test_reverse_linked_list -v
```

The tests cover a multi-node list, an empty list, a single node, and a
two-node list.

## Complexity

Let `n` be the number of nodes.

- **Time:** O(n), because each node is visited exactly once.
- **Auxiliary space:** O(1), because the algorithm changes links using a
  fixed number of references and does not create another list.
