"""DSA Exercise: Contains Duplicate.

Problem:
Given a list of integers, determine whether any value appears at least
twice. Return True if a duplicate exists; otherwise, return False.

Approach:
Use a set to remember numbers already visited. Set membership is O(1)
on average, so this is more efficient than checking every pair.
"""


def contains_duplicate(numbers: list[int]) -> bool:
    """Return True if numbers contains a repeated value."""
    seen = set()

    for number in numbers:
        if number in seen:
            return True

        seen.add(number)

    return False


def main() -> None:
    """Run examples and basic checks."""
    test_cases = [
        ([1, 2, 3, 1], True),
        ([1, 2, 3, 4], False),
        ([], False),
        ([7, 7], True),
        ([1, 2, 2, 3, 3], True),
    ]

    for numbers, expected in test_cases:
        result = contains_duplicate(numbers)
        print(f"{numbers} -> {result}")
        assert result == expected, (
            f"Expected {expected} for {numbers}, got {result}"
        )

    print("All tests passed!")


if __name__ == "__main__":
    main()


# Complexity analysis:
# Time: O(n) average — each number is checked and added at most once.
# Space: O(n) — the set can store up to n distinct numbers.
