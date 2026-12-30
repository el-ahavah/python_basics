"""DSA Exercise: Clone Graph.

Create a deep copy of a connected undirected graph.
"""


class Node:
    """A graph node with a value and neighboring nodes."""
    def __init__(self, value: int, neighbors=None):
        self.value = value
        self.neighbors = neighbors if neighbors is not None else []


def clone_graph(node: Node | None) -> Node | None:
    """Return a deep copy of the graph reachable from node."""
    if node is None:
        return None
    copies = {node: Node(node.value)}
    stack = [node]

    while stack:
        current = stack.pop()
        for neighbor in current.neighbors:
            if neighbor not in copies:
                copies[neighbor] = Node(neighbor.value)
                stack.append(neighbor)
            copies[current].neighbors.append(copies[neighbor])
    return copies[node]


def main() -> None:
    first, second, third = Node(1), Node(2), Node(3)
    first.neighbors = [second, third]
    second.neighbors = [first, third]
    third.neighbors = [first, second]
    copied = clone_graph(first)
    print(copied.value, [neighbor.value for neighbor in copied.neighbors])


if __name__ == "__main__":
    main()

# Time: O(V + E). Space: O(V) for the copy map and traversal stack.
