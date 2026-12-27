"""DSA Exercise: Maximum Depth of Binary Tree.

Return the number of nodes on the longest root-to-leaf path.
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


def max_depth(root: TreeNode | None) -> int:
    """Calculate tree height recursively."""
    if root is None:
        return 0

    left_depth = max_depth(root.left)
    right_depth = max_depth(root.right)
    return 1 + max(left_depth, right_depth)


def main() -> None:
    root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    print(max_depth(root))  # 3


if __name__ == "__main__":
    main()


# Time: O(n), because each node is visited once.
# Auxiliary space: O(h) for the recursion stack, where h is tree height.
