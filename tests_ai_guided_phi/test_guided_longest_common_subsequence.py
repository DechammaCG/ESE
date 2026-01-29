import pytest
from src.longest_common_subsequence import longest_common_subsequence

class TestLongestCommonSubsequence:
    def test_programming_gaming(self):
        assert longest_common_subsequence("programming", "gaming") == (6, 'gaming')

    def test_physics_smartphone(self):
        assert longest_common_subsequence("physics", "smartphone") == (2, 'ph')

    def test_computer_food(self):
        assert longest_common_subsequence("computer", "food") == (1, 'o')

    def test_empty_string_y(self):
        assert longest_common_subsequence("", "abc") == (0, '')

    def test_empty_string_x(self):
        assert longest_common_subsequence("abc", "") == (0, '')

    def test_both_empty(self):
        assert longest_common_subsequence("", "") == (0, '')

    def test_no_common(self):
        assert longest_common_subsequence("abc", "def") == (0, '')

    def test_identical(self):
        assert longest_common_subsequence("abc", "abc") == (3, 'abc')

    def test_single_char_match(self):
        assert longest_common_subsequence("a", "a") == (1, 'a')

    def test_single_char_no_match(self):
        assert longest_common_subsequence("a", "b") == (0, '')

    def test_interleaved(self):
        assert longest_common_subsequence("abcdef", "ace") == (3, 'ace')

    def test_no_repeated(self):
        assert longest_common_subsequence("ABCD", "ACBD") == (3, 'ABD')