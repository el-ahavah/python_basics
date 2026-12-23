"""DSA Exercise: Majority Element.

Return the value that occurs more than half the time in a list.
Return None if no majority element exists.
"""


def majority_element(numbers: list[int]) -> int | None:
    """Find a majority candidate with Boyer-Moore, then verify it."""
    if not numbers:
        return None

    candidate = None
    votes = 0

    for number in numbers:
        if votes == 0:
            candidate = number

        if number == candidate:
            votes += 1
        else:
            votes -= 1

    # The algorithm finds a candidate; a second pass verifies majority.
    if numbers.count(candidate) > len(numbers) // 2:
        return candidate

    return None


def main() -> None:
    print(majority_element([3, 2, 3]))          # 3
    print(majority_element([2, 2, 1, 1, 1, 2, 2]))  # 2
    print(majority_element([1, 2, 3]))          # None


if __name__ == "__main__":
    main()


# Time: O(n) — two linear passes.
# Space: O(1) — a fixed number of variables.
