"""Tests for valid_palindrome."""

import unittest
from dsa.valid_palindrome import is_palindrome


class TestIsPalindrome(unittest.TestCase):
    def test_valid_palindromes(self):
        self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))
        self.assertTrue(is_palindrome("racecar"))
        self.assertTrue(is_palindrome(" "))

    def test_invalid_palindromes(self):
        self.assertFalse(is_palindrome("race a car"))
        self.assertFalse(is_palindrome("hello"))


if __name__ == "__main__":
    unittest.main()
