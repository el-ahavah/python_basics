# Valid Anagram

## Problem

Given two strings, determine whether one is an anagram of the other. Two strings are anagrams when they contain exactly the same characters with the same frequency, regardless of character order.

Examples:

- `is_anagram("anagram", "nagaram")` returns `True`.
- `is_anagram("rat", "car")` returns `False`.

## Approach: Character Frequency Counting

1. If the strings have different lengths, return `False` immediately.
2. Loop through the first string and count how many times each character appears in a dictionary.
3. Loop through the second string and reduce the matching character count.
4. Return `False` if a character is missing or its count becomes negative.
5. If the loop finishes, both strings contain the same characters with the same frequencies, so return `True`.

The implementation is case-sensitive. Spaces and punctuation are treated as normal characters; the function does not automatically remove or normalize them.

## Run the solution

From the repository root:

```bash
python dsa/valid_anagram.py
```

## Run the tests

From the repository root:

```bash
python -m unittest dsa.test_valid_anagram -v
```

The tests cover anagrams, non-anagrams, different lengths, empty strings, case sensitivity, spaces, and punctuation.

## Complexity

Let `n` be the length of either string and `k` be the number of distinct characters in the first string.

- **Time:** O(n), because each string is traversed at most once and dictionary operations take O(1) average time.
- **Space:** O(k), for the character-frequency dictionary. In the worst case, this is O(n).
