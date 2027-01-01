"""Minimum Cost to Connect Points using Prim's algorithm."""


def min_cost_connect_points(points: list[list[int]]) -> int:
    """Return the minimum Manhattan-distance cost to connect every point."""
    count = len(points)
    if count <= 1:
        return 0

    visited = [False] * count
    min_distance = [float("inf")] * count
    min_distance[0] = 0
    total_cost = 0

    for _ in range(count):
        current = -1
        for index in range(count):
            if not visited[index] and (current == -1 or min_distance[index] < min_distance[current]):
                current = index
        visited[current] = True
        total_cost += int(min_distance[current])

        x1, y1 = points[current]
        for neighbor, (x2, y2) in enumerate(points):
            if not visited[neighbor]:
                distance = abs(x1 - x2) + abs(y1 - y2)
                min_distance[neighbor] = min(min_distance[neighbor], distance)

    return total_cost


def main() -> None:
    print(min_cost_connect_points([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]))


if __name__ == "__main__":
    main()

# Time: O(V^2). Space: O(V).
