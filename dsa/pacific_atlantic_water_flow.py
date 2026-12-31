"""Pacific Atlantic Water Flow: reverse DFS from both oceans."""
def pacific_atlantic(heights: list[list[int]]) -> list[list[int]]:
    if not heights or not heights[0]:
        return []
    rows, cols = len(heights), len(heights[0])

    def climb(starts: list[tuple[int, int]]) -> set[tuple[int, int]]:
        seen, stack = set(starts), list(starts)
        while stack:
            r, c = stack.pop()
            for nr, nc in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)):
                if (0 <= nr < rows and 0 <= nc < cols and (nr,nc) not in seen
                        and heights[nr][nc] >= heights[r][c]):
                    seen.add((nr,nc))
                    stack.append((nr,nc))
        return seen

    pacific = [(r,0) for r in range(rows)] + [(0,c) for c in range(cols)]
    atlantic = [(r,cols-1) for r in range(rows)] + [(rows-1,c) for c in range(cols)]
    return [[r,c] for r,c in sorted(climb(pacific) & climb(atlantic))]


def main() -> None:
    sample = [[1,2,2,3],[3,2,3,4],[2,4,5,3],[6,7,1,4]]
    print(pacific_atlantic(sample))


if __name__ == "__main__":
    main()

# Time and space: O(rows * columns).
