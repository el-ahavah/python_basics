"""DSA Exercise: Two Sum.

Problem:
Given a list of integers and a target, return the indices of the two
different elements whose values add up to the target.

Assumption:
Exactly one valid pair exists. The same list element cannot be used twice.
"""


def two_sum(numbers: list[int], target: int) -> list[int]:
    """Return the indices of two values that add up to target.

    A dictionary stores each previously visited number and its index.
    For each number, check whether its complement has already appeared.
    """
    seen = {}

    for index, number in enumerate(numbers):
        complement = target - number

        if complement in seen:
            return [seen[complement], index]

        seen[number] = index

    return []


def main() -> None:
    """Run example inputs."""
    examples = [
        ([2, 7, 11, 15], 9),
        ([3, 2, 4], 6),
        ([3, 3], 6),
    ]

    for numbers, target in examples:
        print(f"numbers={numbers}, target={target} -> {two_sum(numbers, target)}")


if __name__ == "__main__":
    main()


# Complexity:
# Time: O(n) average — each element is visited once, with O(1) average
# dictionary lookup and insertion.
# Space: O(n) — in the worst case, the dictionary stores n elements.
