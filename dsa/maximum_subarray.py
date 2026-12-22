"""DSA Exercise: Maximum Subarray.

Find the largest sum of any non-empty contiguous subarray.
Uses Kadane's algorithm.
"""


def max_subarray_sum(numbers: list[int]) -> int:
    """Return the largest contiguous-subarray sum.

    Raise ValueError for an empty list because no non-empty subarray exists.
    """
    if not numbers:
        raise ValueError("numbers must contain at least one value")

    current_sum = numbers[0]
    best_sum = numbers[0]

    for number in numbers[1:]:
        current_sum = max(number, current_sum + number)
        best_sum = max(best_sum, current_sum)

    return best_sum


def main() -> None:
    print(max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6
    print(max_subarray_sum([-3, -1, -2]))  # -1


if __name__ == "__main__":
    main()


# Time: O(n), because each number is processed once.
# Space: O(1), because only two running sums are stored.
