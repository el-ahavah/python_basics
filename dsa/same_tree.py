"""DSA Exercise: Same Tree.

Determine whether two binary trees have identical structure and values.
"""


class TreeNode:
    """A node in a binary tree."""

    def __init__(
        self,
        value: int,
        left: "TreeNode | None" = None,
        right: "TreeNode | None" = None,
    ):
        self.value = value
        self.left = left
        self.right = right


def is_same_tree(first: TreeNode | None, second: TreeNode | None) -> bool:
    """Compare corresponding nodes recursively."""
    if first is None and second is None:
        return True

    if first is None or second is None:
        return False

    if first.value != second.value:
        return False

    return (
        is_same_tree(first.left, second.left)
        and is_same_tree(first.right, second.right)
    )


def main() -> None:
    first = TreeNode(1, TreeNode(2), TreeNode(3))
    second = TreeNode(1, TreeNode(2), TreeNode(3))
    third = TreeNode(1, TreeNode(2), None)

    print(is_same_tree(first, second))  # True
    print(is_same_tree(first, third))   # False


if __name__ == "__main__":
    main()


# Time: O(n) for trees of equal size; comparison stops at the first mismatch.
# Auxiliary space: O(h) for recursive calls, where h is tree height.
