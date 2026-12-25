"""DSA Exercise: Reverse Linked List.

Reverse a singly linked list in place and return its new head.
"""


class ListNode:
    """A node in a singly linked list."""

    def __init__(self, value: int, next_node: "ListNode | None" = None):
        self.value = value
        self.next = next_node


def reverse_list(head: ListNode | None) -> ListNode | None:
    """Reverse the links iteratively and return the new head."""
    previous = None
    current = head

    while current is not None:
        next_node = current.next  # Save the rest of the list.
        current.next = previous    # Reverse the current link.
        previous = current         # Advance the previous pointer.
        current = next_node        # Continue with the saved next node.

    return previous


def build_linked_list(values: list[int]) -> ListNode | None:
    """Create a linked list from values, preserving their order."""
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


def linked_list_to_list(head: ListNode | None) -> list[int]:
    """Convert a linked list to a Python list for display and testing."""
    values = []
    current = head

    while current is not None:
        values.append(current.value)
        current = current.next

    return values


def main() -> None:
    head = build_linked_list([1, 2, 3, 4, 5])
    reversed_head = reverse_list(head)
    print(linked_list_to_list(reversed_head))  # [5, 4, 3, 2, 1]


if __name__ == "__main__":
    main()


# Time: O(n), because each node is visited once.
# Space: O(1) auxiliary space, because links are changed in place.
