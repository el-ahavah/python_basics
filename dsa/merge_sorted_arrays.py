"""DSA Exercise: Merge Two Sorted Arrays.

Combine two lists sorted in ascending order into one sorted list.
The input lists are not modified.
"""


def merge_sorted_arrays(first: list[int], second: list[int]) -> list[int]:
    """Return a new sorted list containing values from both inputs."""
    merged = []
    first_index = 0
    second_index = 0

    while first_index < len(first) and second_index < len(second):
        if first[first_index] <= second[second_index]:
            merged.append(first[first_index])
            first_index += 1
        else:
            merged.append(second[second_index])
            second_index += 1

    # Append any values left in either input.
    merged.extend(first[first_index:])
    merged.extend(second[second_index:])
    return merged


def main() -> None:
    print(merge_sorted_arrays([1, 3, 5], [2, 4, 6]))
    print(merge_sorted_arrays([], [1, 2, 3]))


if __name__ == "__main__":
    main()


# Time: O(n + m), where n and m are the input lengths.
# Space: O(n + m) for the new merged list.
