"""DSA Exercise: Product of Array Except Self.

Return a list where each position contains the product of every input
value except the value at that position. Do not use division.
"""


def product_except_self(numbers: list[int]) -> list[int]:
    """Build products with prefix and suffix passes."""
    result = [1] * len(numbers)

    prefix_product = 1
    for index in range(len(numbers)):
        result[index] = prefix_product
        prefix_product *= numbers[index]

    suffix_product = 1
    for index in range(len(numbers) - 1, -1, -1):
        result[index] *= suffix_product
        suffix_product *= numbers[index]

    return result


def main() -> None:
    print(product_except_self([1, 2, 3, 4]))  # [24, 12, 8, 6]
    print(product_except_self([-1, 1, 0, -3, 3]))  # [0, 0, 9, 0, 0]


if __name__ == "__main__":
    main()


# Time: O(n), using two passes through the list.
# Auxiliary space: O(1), excluding the output list.
