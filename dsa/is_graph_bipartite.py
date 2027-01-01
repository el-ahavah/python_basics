"""Check whether an undirected graph is bipartite using BFS."""


def is_bipartite(graph: list[list[int]]) -> bool:
    """Return True if vertices can be split into two non-adjacent groups."""
    colors = [0] * len(graph)  # 0 = uncolored, 1 and -1 = two groups
    for start in range(len(graph)):
        if colors[start] != 0:
            continue
        colors[start] = 1
        queue = [start]
        head = 0
        while head < len(queue):
            node = queue[head]
            head += 1
            for neighbor in graph[node]:
                if colors[neighbor] == 0:
                    colors[neighbor] = -colors[node]
                    queue.append(neighbor)
                elif colors[neighbor] == colors[node]:
                    return False
    return True


def main() -> None:
    print(is_bipartite([[1, 3], [0, 2], [1, 3], [0, 2]]))


if __name__ == "__main__":
    main()

# Time: O(V + E). Space: O(V).
