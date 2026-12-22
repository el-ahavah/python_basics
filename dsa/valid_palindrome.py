"""DSA Exercise: Valid Palindrome.

Determine whether a string is a palindrome after keeping only letters
and digits and ignoring letter case.
"""


def is_palindrome(text: str) -> bool:
    """Return True when the normalized text reads the same both ways."""
    left = 0
    right = len(text) - 1

    while left < right:
        if not text[left].isalnum():
            left += 1
        elif not text[right].isalnum():
            right -= 1
        elif text[left].lower() != text[right].lower():
            return False
        else:
            left += 1
            right -= 1

    return True


def main() -> None:
    examples = ["A man, a plan, a canal: Panama", "race a car", " "]
    for example in examples:
        print(f"{example!r} -> {is_palindrome(example)}")


if __name__ == "__main__":
    main()


# Time: O(n), where n is the string length; each pointer moves inward.
# Space: O(1), because the solution compares characters in place.
