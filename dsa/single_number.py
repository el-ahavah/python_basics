"""DSA Exercise: Single Number.

Every value in the list appears twice except for one value.
Return the value that appears only once.
"""


def single_number(numbers: list[int]) -> int:
    """Find the unpaired value using the XOR operation.

    Raise ValueError if the list is empty or no unique value exists.
    """
    if not numbers:
        raise ValueError("numbers must not be empty")

    result = 0
    for number in numbers:
        result ^= number

    # XOR cancels equal pairs: a ^ a == 0 and a ^ 0 == a.
    if numbers.count(result) != 1:
        raise ValueError("input must contain exactly one unpaired value")

    return result


def main() -> None:
    print(single_number([2, 2, 1]))        # 1
    print(single_number([4, 1, 2, 1, 2]))  # 4


if __name__ == "__main__":
    main()


# Time: O(n) — one traversal plus a validation count.
# Space: O(1) — only one accumulator is used.
