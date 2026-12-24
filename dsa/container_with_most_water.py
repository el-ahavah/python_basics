"""DSA Exercise: Container With Most Water.

Given non-negative heights, choose two positions that form a container
holding the greatest possible amount of water.
"""


def max_area(heights: list[int]) -> int:
    """Return the maximum area using the two-pointer technique."""
    left = 0
    right = len(heights) - 1
    best_area = 0

    while left < right:
        width = right - left
        height = min(heights[left], heights[right])
        best_area = max(best_area, width * height)

        # The shorter side limits the area, so move that pointer inward.
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1

    return best_area


def main() -> None:
    print(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]))  # 49
    print(max_area([1, 1]))  # 1


if __name__ == "__main__":
    main()


# Time: O(n), because each pointer moves inward at most n times.
# Space: O(1), because only a fixed number of variables are used.
