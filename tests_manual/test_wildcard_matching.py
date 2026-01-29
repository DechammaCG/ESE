import pytest
from src.wildcard_matching import is_match

class TestWildcardMatching:
    def test_empty_both(self):
        assert is_match("", "") is True

    def test_mismatch_length(self):
        assert is_match("aa", "a") is False

    def test_exact_match(self):
        assert is_match("abc", "abc") is True

    def test_star_at_start(self):
        assert is_match("abc", "*c") is True

    def test_star_at_end(self):
        assert is_match("abc", "a*") is True

    def test_wrapped_star(self):
        assert is_match("abc", "*a*") is True

    def test_question_marks(self):
        assert is_match("abc", "?b?") is True

    def test_star_question_mix(self):
        assert is_match("abc", "*?") is True

    def test_mismatch_with_star(self):
        assert is_match("abc", "a*d") is False

    def test_mismatch_with_star_question(self):
        assert is_match("abc", "a*c?") is False

    def test_complex_false(self):
        assert is_match('baaabab', '*****ba*****ba') is False

    def test_complex_true(self):
        assert is_match('baaabab', '*****ba*****ab') is True

    def test_single_star_match(self):
        assert is_match('aa', '*') is True