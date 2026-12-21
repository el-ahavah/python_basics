"""DSA Exercise: Valid Anagram.

Problem:
Given two strings, determine whether the second string is an anagram
of the first. An anagram contains exactly the same characters with the
same frequencies, but possibly in a different order.

This solution is case-sensitive and treats spaces and punctuation as
ordinary characters.
"""


def is_anagram(first: str, second: str) -> bool:
    """Return True if both strings contain the same characters equally often."""
    if len(first) != len(second):
        return False

    character_counts = {}

    # Count every character in the first string.
    for character in first:
        character_counts[character] = character_counts.get(character, 0) + 1

    # Use the second string to reduce those counts.
    for character in second:
        if character not in character_counts:
            return False

        character_counts[character] -= 1

        # A negative count means this character appears too many times.
        if character_counts[character] < 0:
            return False

    return True


def main() -> None:
    """Run a few examples of the solution."""
    examples = [
        ("anagram", "nagaram"),
        ("rat", "car"),
        ("listen", "silent"),
        ("aabb", "bbaa"),
    ]

    for first, second in examples:
        print(f"{first!r} and {second!r}: {is_anagram(first, second)}")


if __name__ == "__main__":
    main()


# Complexity:
# Time: O(n) — each string is traversed at most once.
# Space: O(k) — the dictionary stores the distinct characters in first,
# where k is the number of distinct characters (at most n).
