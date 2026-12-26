"""DSA Exercise: Middle of the Linked List.

Return the middle node of a singly linked list. For an even number of
nodes, return the second of the two middle nodes.
"""


class ListNode:
    """A node in a singly linked list."""

    def __init__(self, value: int, next_node: "ListNode | None" = None):
        self.value = value
        self.next = next_node


def middle_node(head: ListNode | None) -> ListNode | None:
    """Find the middle node using slow and fast pointers."""
    slow = head
    fast = head

    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

    return slow


def build_linked_list(values: list[int]) -> ListNode | None:
    """Build a linked list from a list of values."""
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
    head = build_linked_list([1, 2, 3, 4, 5])
    middle = middle_node(head)
    print(middle.value if middle else None)  # 3


if __name__ == "__main__":
    main()


# Time: O(n), because the fast pointer traverses the list once.
# Space: O(1), because only two pointers are used.
