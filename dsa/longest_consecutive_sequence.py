"""DSA Exercise: Longest Consecutive Sequence.

Return the length of the longest run of consecutive integer values.
The numbers do not need to appear next to each other in the input list.
"""


def longest_consecutive(numbers: list[int]) -> int:
    """Find the longest consecutive run in O(n) average time."""
    values = set(numbers)
    longest = 0

    for number in values:
        # Only start counting at the beginning of a consecutive run.
        if number - 1 not in values:
            current = number
            current_length = 1

            while current + 1 in values:
                current += 1
                current_length += 1

            longest = max(longest, current_length)

    return longest


def main() -> None:
    print(longest_consecutive([100, 4, 200, 1, 3, 2]))  # 4
    print(longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]))  # 9


if __name__ == "__main__":
    main()


# Time: O(n) average. Each distinct value is visited, and each run is
# scanned only from its starting value.
# Space: O(n) for the set of distinct values.
