"""DSA Exercise: Rotting Oranges.

Return the minutes needed for all reachable fresh oranges to become rotten.
"""


from collections import deque


def oranges_rotting(grid: list[list[int]]) -> int:
    """Return elapsed minutes, or -1 if a fresh orange cannot be reached."""
    if not grid or not grid[0]:
        return 0
    rows, columns = len(grid), len(grid[0])
    queue = deque()
    fresh = 0

    for row in range(rows):
        for column in range(columns):
            if grid[row][column] == 2:
                queue.append((row, column, 0))
            elif grid[row][column] == 1:
                fresh += 1

    minutes = 0
    while queue:
        row, column, elapsed = queue.popleft()
        minutes = max(minutes, elapsed)
        for next_row, next_column in (
            (row - 1, column), (row + 1, column),
            (row, column - 1), (row, column + 1),
        ):
            if (
                0 <= next_row < rows
                and 0 <= next_column < columns
                and grid[next_row][next_column] == 1
            ):
                grid[next_row][next_column] = 2
                fresh -= 1
                queue.append((next_row, next_column, elapsed + 1))

    return minutes if fresh == 0 else -1


def main() -> None:
    print(oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]))  # 4


if __name__ == "__main__":
    main()

# Time: O(rows * columns). Space: O(rows * columns) for the BFS queue.
