"""DSA Exercise: Binary Tree Level Order Traversal.

Return the node values grouped by depth, from left to right.
"""

from collections import deque


class TreeNode:
    """A node in a binary tree."""

    def __init__(self, value: int, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def level_order(root: TreeNode | None) -> list[list[int]]:
    """Traverse a tree breadth-first and return one list per level."""
    if root is None:
        return []

    result = []
    queue = deque([root])

    while queue:
        level_values = []

        # Process only the nodes that belong to this level.
        for _ in range(len(queue)):
            node = queue.popleft()
            level_values.append(node.value)

            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)

        result.append(level_values)

    return result


def main() -> None:
    root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    print(level_order(root))  # [[3], [9, 20], [15, 7]]


if __name__ == "__main__":
    main()


# Time: O(n), because every node is visited once.
# Space: O(n) for the queue and returned level values.
