"""DSA Exercise: Path Sum.

Determine whether a root-to-leaf path adds up to a target sum.
A leaf is a node with no left or right child.
"""


class TreeNode:
    """A node in a binary tree."""

    def __init__(self, value: int, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def has_path_sum(root: TreeNode | None, target_sum: int) -> bool:
    """Return True when at least one root-to-leaf path has the target sum."""
    if root is None:
        return False

    remaining = target_sum - root.value

    if root.left is None and root.right is None:
        return remaining == 0

    return (
        has_path_sum(root.left, remaining)
        or has_path_sum(root.right, remaining)
    )


def main() -> None:
    root = TreeNode(
        5,
        TreeNode(4, TreeNode(11, TreeNode(7), TreeNode(2))),
        TreeNode(8, TreeNode(13), TreeNode(4, None, TreeNode(1))),
    )
    print(has_path_sum(root, 22))  # True
    print(has_path_sum(root, 26))  # True


if __name__ == "__main__":
    main()


# Time: O(n) in the worst case, because nodes may all be visited.
# Auxiliary space: O(h) for recursive calls, where h is tree height.
