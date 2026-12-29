"""DSA Exercise: Diameter of a Binary Tree.

Return the number of edges on the longest path between any two nodes.
"""


class TreeNode:
    """A node in a binary tree."""
    def __init__(self, value: int, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def diameter_of_binary_tree(root: TreeNode | None) -> int:
    """Calculate the tree diameter in edges using one post-order traversal."""
    diameter = 0

    def height(node: TreeNode | None) -> int:
        nonlocal diameter
        if node is None:
            return 0
        left_height = height(node.left)
        right_height = height(node.right)
        diameter = max(diameter, left_height + right_height)
        return 1 + max(left_height, right_height)

    height(root)
    return diameter


def main() -> None:
    root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
    print(diameter_of_binary_tree(root))  # 3


if __name__ == "__main__":
    main()

# Time: O(n), because every node is visited once.
# Auxiliary space: O(h) for recursion, where h is tree height.
