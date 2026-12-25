"""DSA Exercise: 3Sum.

Return all unique triplets whose values add up to zero.
The returned triplets are sorted, and duplicate triplets are omitted.
"""


def three_sum(numbers: list[int]) -> list[list[int]]:
    """Find unique zero-sum triplets using sorting and two pointers."""
    ordered = sorted(numbers)
    triplets = []

    for index in range(len(ordered) - 2):
        if index > 0 and ordered[index] == ordered[index - 1]:
            continue

        # Since the list is sorted, no later first value can make zero.
        if ordered[index] > 0:
            break

        left = index + 1
        right = len(ordered) - 1

        while left < right:
            total = ordered[index] + ordered[left] + ordered[right]

            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                triplets.append([ordered[index], ordered[left], ordered[right]])
                left += 1
                right -= 1

                # Skip repeated values so each triplet is included once.
                while left < right and ordered[left] == ordered[left - 1]:
                    left += 1
                while left < right and ordered[right] == ordered[right + 1]:
                    right -= 1

    return triplets


def main() -> None:
    print(three_sum([-1, 0, 1, 2, -1, -4]))
    # [[-1, -1, 2], [-1, 0, 1]]


if __name__ == "__main__":
    main()


# Time: O(n^2), dominated by the outer loop and two-pointer scan.
# Space: O(n) for the sorted copy (excluding the returned triplets).
