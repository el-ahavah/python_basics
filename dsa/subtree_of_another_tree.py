"""DSA Exercise: Subtree of Another Tree.

Determine whether one tree occurs as a complete subtree of another.
"""


class TreeNode:
    """A node in a binary tree."""
    def __init__(self, value: int, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def same_tree(first: TreeNode | None, second: TreeNode | None) -> bool:
    """Return whether two trees have identical structure and values."""
    if first is None or second is None:
        return first is second
    return (
        first.value == second.value
        and same_tree(first.left, second.left)
        and same_tree(first.right, second.right)
    )


def is_subtree(root: TreeNode | None, candidate: TreeNode | None) -> bool:
    """Return True when candidate is a subtree rooted somewhere in root."""
    if candidate is None:
        return True
    if root is None:
        return False
    return (
        same_tree(root, candidate)
        or is_subtree(root.left, candidate)
        or is_subtree(root.right, candidate)
    )


def main() -> None:
    root = TreeNode(3, TreeNode(4, TreeNode(1), TreeNode(2)), TreeNode(5))
    candidate = TreeNode(4, TreeNode(1), TreeNode(2))
    print(is_subtree(root, candidate))  # True


if __name__ == "__main__":
    main()

# Time: O(n * m) worst case for n host nodes and m candidate nodes.
# Auxiliary space: O(h + k) for recursive calls in both trees.
