"""DSA Exercise: Move Zeroes.

Move all zeroes to the end of a list while keeping the relative order
of non-zero values. Modify the list in place.
"""


def move_zeroes(numbers: list[int]) -> None:
    """Move zeroes to the end without changing non-zero order."""
    next_position = 0

    for number in numbers:
        if number != 0:
            numbers[next_position] = number
            next_position += 1

    while next_position < len(numbers):
        numbers[next_position] = 0
        next_position += 1


def main() -> None:
    numbers = [0, 1, 0, 3, 12]
    move_zeroes(numbers)
    print(numbers)  # [1, 3, 12, 0, 0]


if __name__ == "__main__":
    main()


# Time: O(n), because the list is traversed a constant number of times.
# Space: O(1), because the list is modified in place.
