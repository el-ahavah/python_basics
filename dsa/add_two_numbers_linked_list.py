"""DSA Exercise: Add Two Numbers.

Each linked list stores a non-negative integer in reverse digit order.
Add the represented numbers and return the sum in the same format.
"""


class ListNode:
    """A node containing one digit of a number."""

    def __init__(self, value: int, next_node: "ListNode | None" = None):
        self.value = value
        self.next = next_node


def add_two_numbers(
    first: ListNode | None, second: ListNode | None
) -> ListNode | None:
    """Add two reverse-order digit lists, carrying between positions."""
    dummy = ListNode(0)
    current = dummy
    carry = 0

    while first is not None or second is not None or carry:
        first_digit = first.value if first is not None else 0
        second_digit = second.value if second is not None else 0

        total = first_digit + second_digit + carry
        carry = total // 10
        current.next = ListNode(total % 10)
        current = current.next

        if first is not None:
            first = first.next
        if second is not None:
            second = second.next

    return dummy.next


def build_linked_list(digits: list[int]) -> ListNode | None:
    """Build a linked list from digits in reverse order."""
    head = None
    tail = None

    for digit in digits:
        if not 0 <= digit <= 9:
            raise ValueError("each node must contain a digit from 0 to 9")
        node = ListNode(digit)
        if head is None:
            head = node
        else:
            tail.next = node
        tail = node

    return head


def linked_list_to_list(head: ListNode | None) -> list[int]:
    """Convert a digit list to Python values for display and tests."""
    digits = []
    while head is not None:
        digits.append(head.value)
        head = head.next
    return digits


def main() -> None:
    first = build_linked_list([2, 4, 3])   # 342
    second = build_linked_list([5, 6, 4])  # 465
    result = add_two_numbers(first, second)
    print(linked_list_to_list(result))  # [7, 0, 8] represents 807


if __name__ == "__main__":
    main()


# Time: O(max(n, m)), where n and m are the input list lengths.
# Space: O(max(n, m)) for the result list.
