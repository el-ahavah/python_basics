"""DSA Exercise: Lowest Common Ancestor of a Binary Tree.

Return the deepest node that is an ancestor of both target nodes.
"""


class TreeNode:
    """A node in a binary tree."""
    def __init__(self, value: int, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def lowest_common_ancestor(root: TreeNode | None, first: TreeNode, second: TreeNode) -> TreeNode | None:
    """Find the lowest common ancestor; targets are assumed to exist in the tree."""
    if root is None or root is first or root is second:
        return root
    left = lowest_common_ancestor(root.left, first, second)
    right = lowest_common_ancestor(root.right, first, second)
    if left is not None and right is not None:
        return root
    return left if left is not None else right


def main() -> None:
    left = TreeNode(5, TreeNode(6), TreeNode(2, TreeNode(7), TreeNode(4)))
    right = TreeNode(1, TreeNode(0), TreeNode(8))
    root = TreeNode(3, left, right)
    print(lowest_common_ancestor(root, left.left, left.right.right).value)  # 5


if __name__ == "__main__":
    main()

# Time: O(n). Auxiliary space: O(h) for recursion, where h is tree height.
