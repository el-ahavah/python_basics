"""DSA Exercise: Binary Search.

Find the index of a target in a sorted list. Return -1 when it is absent.
The input list must already be sorted in ascending order.
"""


def binary_search(numbers: list[int], target: int) -> int:
    """Return the target index using an iterative binary search."""
    left = 0
    right = len(numbers) - 1

    while left <= right:
        middle = (left + right) // 2

        if numbers[middle] == target:
            return middle
        if numbers[middle] < target:
            left = middle + 1
        else:
            right = middle - 1

    return -1


def main() -> None:
    numbers = [1, 3, 5, 7, 9, 11]
    print(binary_search(numbers, 7))   # 3
    print(binary_search(numbers, 4))   # -1


if __name__ == "__main__":
    main()


# Time: O(log n), because the search range is halved each iteration.
# Space: O(1), because only a fixed number of variables are used.
