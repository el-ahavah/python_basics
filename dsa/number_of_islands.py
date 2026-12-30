"""DSA Exercise: Number of Islands.

Count connected groups of land cells in a grid using depth-first search.
"""


def num_islands(grid: list[list[str]]) -> int:
    """Return the number of four-directionally connected islands."""
    if not grid:
        return 0
    rows, columns = len(grid), len(grid[0])
    visited = set()
    islands = 0

    for row in range(rows):
        for column in range(columns):
            if grid[row][column] != "1" or (row, column) in visited:
                continue
            islands += 1
            stack = [(row, column)]
            visited.add((row, column))
            while stack:
                current_row, current_column = stack.pop()
                for next_row, next_column in (
                    (current_row - 1, current_column),
                    (current_row + 1, current_column),
                    (current_row, current_column - 1),
                    (current_row, current_column + 1),
                ):
                    position = (next_row, next_column)
                    if (
                        0 <= next_row < rows
                        and 0 <= next_column < columns
                        and grid[next_row][next_column] == "1"
                        and position not in visited
                    ):
                        visited.add(position)
                        stack.append(position)
    return islands


def main() -> None:
    sample = [
        ["1", "1", "0", "0"],
        ["1", "0", "0", "1"],
        ["0", "0", "1", "1"],
    ]
    print(num_islands(sample))  # 2


if __name__ == "__main__":
    main()

# Time: O(rows * columns). Space: O(rows * columns) for visited and stack.
