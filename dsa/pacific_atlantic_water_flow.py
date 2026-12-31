"""DSA Exercise: Pacific Atlantic Water Flow.

Return every cell from which water can reach both oceans.
"""

def pacific_atlantic(heights: list[list[int]]) -> list[list[int]]:
    """Return sorted [row, column] coordinates that reach both oceans."""
    if not heights or not heights[0]:
        return []
    rows, columns = len(heights), len(heights[0])

    def reverse_reachable(starts: list[tuple[int, int]]) -> set[tuple[int, int]]:
        # Reverse the water direction: move from a cell to equal-or-higher cells.
        seen = set(starts)
        stack = list(starts)
        while stack:
            row, column = stack.pop()
            for nr, nc in ((row - 1, column), (row + 1, column),
                           (row, column - 1), (row, column + 1)):
                if (0 <= nr < rows and 0 <= nc < columns
                        and (nr, nc) not in seen
                        and heights[nr][nc] >= heights[row][column]):
                    seen.add((nr, nc))
                    stack.append((nr, nc))
        return seen

    pacific = ([(r, 0) for r in range(rows)]
               + [(0, c) for c in range(columns)])
    atlantic = ([(r, columns - 1) for r in range(rows)]
                + [(rows - 1, c) for c in range(columns)])
    common = reverse_reachable(pacific) & reverse_reachable(atlantic)
    return [[r, c] for r, c in sorted(common)]


def main() -> None:
    heights = [[1, 2, 2, 3], [3, 2, 3, 4], [2, 4, 5, 3], [6, 7, 1, 4]]
    print(pacific_atlantic(heights))


if __name__ == "__main__":
    main()

# Time: O(rows * columns). Space: O(rows * columns).
