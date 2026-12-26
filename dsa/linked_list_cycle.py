"""DSA Exercise: Linked List Cycle.

Determine whether a singly linked list contains a cycle.
Uses Floyd's slow-and-fast pointer algorithm.
"""


class ListNode:
    """A node in a singly linked list."""

    def __init__(self, value: int, next_node: "ListNode | None" = None):
        self.value = value
        self.next = next_node


def has_cycle(head: ListNode | None) -> bool:
    """Return True if following next pointers eventually revisits a node."""
    slow = head
    fast = head

    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

        if slow is fast:
            return True

    return False


def build_linked_list(values: list[int]) -> ListNode | None:
    """Build a non-circular linked list from values."""
    head = None
    tail = None

    for value in values:
        node = ListNode(value)
        if head is None:
            head = node
        else:
            tail.next = node
        tail = node

    return head


def main() -> None:
    head = build_linked_list([3, 2, 0, -4])
    print(has_cycle(head))  # False

    # Create a cycle by connecting the last node to the second node.
    second = head.next
    tail = head
    while tail.next is not None:
        tail = tail.next
    tail.next = second
    print(has_cycle(head))  # True


if __name__ == "__main__":
    main()


# Time: O(n), because each pointer advances at most proportionally to n.
# Space: O(1), because no set or additional collection is needed.
