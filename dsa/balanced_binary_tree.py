"""DSA Exercise: Balanced Binary Tree.

A binary tree is height-balanced when the heights of its two subtrees
differ by no more than one at every node.
"""


class TreeNode:
    """A node in a binary tree."""

    def __init__(self, value: int, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def is_balanced(root: TreeNode | None) -> bool:
    """Check balance bottom-up; -1 is a sentinel for an unbalanced subtree."""

    def height(node: TreeNode | None) -> int:
        if node is None:
            return 0

        left_height = height(node.left)
        if left_height == -1:
            return -1

        right_height = height(node.right)
        if right_height == -1:
            return -1

        if abs(left_height - right_height) > 1:
            return -1

        return 1 + max(left_height, right_height)

    return height(root) != -1


def main() -> None:
    balanced = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    unbalanced = TreeNode(1, TreeNode(2, TreeNode(3)))
    print(is_balanced(balanced))    # True
    print(is_balanced(unbalanced))  # False


if __name__ == "__main__":
    main()


# Time: O(n), because each node's height is computed once.
# Auxiliary space: O(h) for the recursion stack, where h is tree height.
