"""DSA Exercise: Invert Binary Tree.

Swap the left and right child of every node in a binary tree.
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


def invert_tree(root: TreeNode | None) -> TreeNode | None:
    """Invert a tree recursively and return its root."""
    if root is None:
        return None

    root.left, root.right = root.right, root.left
    invert_tree(root.left)
    invert_tree(root.right)
    return root


def build_tree(values: list[int | None]) -> TreeNode | None:
    """Build a binary tree from level-order values; None means no node."""
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = [root]
    index = 1

    while queue and index < len(values):
        node = queue.pop(0)

        if index < len(values) and values[index] is not None:
            node.left = TreeNode(values[index])
            queue.append(node.left)
        index += 1

        if index < len(values) and values[index] is not None:
            node.right = TreeNode(values[index])
            queue.append(node.right)
        index += 1

    return root


def level_order_values(root: TreeNode | None) -> list[int | None]:
    """Return level-order values, retaining None placeholders internally."""
    if root is None:
        return []

    result = []
    queue = [root]
    while queue:
        node = queue.pop(0)
        if node is None:
            result.append(None)
            continue
        result.append(node.value)
        if node.left is not None or node.right is not None:
            queue.append(node.left)
            queue.append(node.right)

    while result and result[-1] is None:
        result.pop()
    return result


def main() -> None:
    root = build_tree([4, 2, 7, 1, 3, 6, 9])
    invert_tree(root)
    print(level_order_values(root))  # [4, 7, 2, 9, 6, 3, 1]


if __name__ == "__main__":
    main()


# Time: O(n), because every node is visited once.
# Auxiliary space: O(h) recursion stack, where h is the tree height.
