"""DSA Exercise: Binary Tree Right Side View.

Return the value visible at each depth when viewing a tree from the right.
"""


class TreeNode:
    """A node in a binary tree."""
    def __init__(self, value: int, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def right_side_view(root: TreeNode | None) -> list[int]:
    """Return the rightmost node value at every tree depth."""
    visible = []

    def visit(node: TreeNode | None, depth: int) -> None:
        if node is None:
            return
        if depth == len(visible):
            visible.append(node.value)
        visit(node.right, depth + 1)
        visit(node.left, depth + 1)

    visit(root, 0)
    return visible


def main() -> None:
    root = TreeNode(1, TreeNode(2, None, TreeNode(5)), TreeNode(3, None, TreeNode(4)))
    print(right_side_view(root))  # [1, 3, 4]


if __name__ == "__main__":
    main()

# Time: O(n), because every node is visited once.
# Auxiliary space: O(h) for recursion, where h is tree height.
