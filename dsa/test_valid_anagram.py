"""Unit tests for the Valid Anagram exercise."""

import unittest

from dsa.valid_anagram import is_anagram


class TestIsAnagram(unittest.TestCase):
    """Check normal cases and important edge cases."""

    def test_anagrams(self):
        self.assertTrue(is_anagram("anagram", "nagaram"))
        self.assertTrue(is_anagram("listen", "silent"))
        self.assertTrue(is_anagram("aabb", "bbaa"))

    def test_non_anagrams(self):
        self.assertFalse(is_anagram("rat", "car"))
        self.assertFalse(is_anagram("aabb", "abbb"))

    def test_different_lengths(self):
        self.assertFalse(is_anagram("a", "aa"))

    def test_empty_strings(self):
        self.assertTrue(is_anagram("", ""))

    def test_case_sensitive_comparison(self):
        self.assertFalse(is_anagram("Listen", "silent"))

    def test_spaces_and_punctuation_are_characters(self):
        self.assertTrue(is_anagram("A1!", "!1A"))
        self.assertFalse(is_anagram("a b", "ab "))


if __name__ == "__main__":
    unittest.main()
