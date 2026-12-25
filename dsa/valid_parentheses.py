"""DSA Exercise: Valid Parentheses.

Check whether brackets in a string are correctly opened and closed.
Only the bracket characters (), [], and {} are accepted; other characters
make the input invalid.
"""


def is_valid_parentheses(text: str) -> bool:
    """Return True if every opening bracket has the correct closing pair."""
    matching_openers = {
        ")": "(",
        "]": "[",
        "}": "{",
    }
    opening_brackets = set(matching_openers.values())
    stack = []

    for character in text:
        if character in opening_brackets:
            stack.append(character)
        elif character in matching_openers:
            if not stack or stack.pop() != matching_openers[character]:
                return False
        else:
            return False

    return not stack


def main() -> None:
    print(is_valid_parentheses("()[]{}"))  # True
    print(is_valid_parentheses("(]"))      # False
    print(is_valid_parentheses("{[]}"))    # True


if __name__ == "__main__":
    main()


# Time: O(n), because each character is processed once.
# Space: O(n) in the worst case for the stack of opening brackets.
