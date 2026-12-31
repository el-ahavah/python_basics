"""DSA Exercise: Pacific Atlantic Water Flow.

Return coordinates from which water can flow to both oceans.
"""


def pacific_atlantic(heights: list[list[int]]) -> list[list[int]]:
    """Find cells that can reach both the Pacific and Atlantic oceans."""
    if not heights or not heights[0]:
        return []
    rows, columns = len(heights), len(heights[0])

    def reachable(starts: list[tuple[int, int]]) -> set[tuple[int, int]]:
        seen = set(starts)
        stack = list(starts)
        while stack:
            row, column = stack.pop()
            for next_row, next_column in (
                (row - 1, column), (row + 1, column),
                (row, column - 1), (row, column + 1),
            ):
                position = (next_row, next_column)
                if (
                    0 <= next_row < rows
                    and 0 <= next_column < columns
                    and position not in seen
                    and heights[next_row][next_column] >= heights[row][column]
                ):
                    seen.add(position)
                    stack.append(position)
        return seen

    pacific_starts = (
        [(row, 0) for row in range(rows)]
        + [(0, column) for column in range(columns)]
    )
    atlantic_starts = (
        [(row, columns - 1) for row in range(rows)]
        + [(rows - 1, column) for column in range(columns)]
    )
    both = reachable(pacific_starts) & reachable(atlantic_starts)
    return [[row, column] for row, column in sorted(both)]


def main() -> None:
    sample = [[1, 2, 2, 3], [3, 2, 3, 4], [2, 4, 5, 3], [6, 7, 1, 4]]
    print(pacific_atlantic(sample))


if __name__ == "__main__":
    main()

# Time: O(rows * columns). Space: O(rows * columns).
