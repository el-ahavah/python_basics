"""Tests for is_valid_parentheses."""

import unittest
from dsa.valid_parentheses import is_valid_parentheses


class TestValidParentheses(unittest.TestCase):
    def test_valid_sequences(self):
        self.assertTrue(is_valid_parentheses("()"))
        self.assertTrue(is_valid_parentheses("()[]{}"))
        self.assertTrue(is_valid_parentheses("{[]}"))
        self.assertTrue(is_valid_parentheses(""))

    def test_invalid_sequences(self):
        self.assertFalse(is_valid_parentheses("(]"))
        self.assertFalse(is_valid_parentheses("([)]"))
        self.assertFalse(is_valid_parentheses("("))
        self.assertFalse(is_valid_parentheses("]"))

    def test_non_bracket_characters(self):
        self.assertFalse(is_valid_parentheses("a()"))


if __name__ == "__main__":
    unittest.main()
