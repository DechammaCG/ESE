import pytest
from src.regex_match import recursive_match, dp_match

class TestRegexMatch:
    # Tests for recursive_match
    def test_recursive_dot(self):
        assert recursive_match('abc', 'a.c') is True

    def test_recursive_star_complex(self):
        assert recursive_match('abc', 'af*.c') is True

    def test_recursive_star_end(self):
        assert recursive_match('abc', 'a.c*') is True

    def test_recursive_mismatch(self):
        assert recursive_match('abc', 'a.c*d') is False

    def test_recursive_dot_star(self):
        assert recursive_match('aa', '.*') is True

    # Tests for dp_match
    def test_dp_dot(self):
        assert dp_match('abc', 'a.c') is True

    def test_dp_star_complex(self):
        assert dp_match('abc', 'af*.c') is True

    def test_dp_star_end(self):
        assert dp_match('abc', 'a.c*') is True

    def test_dp_mismatch(self):
        assert dp_match('abc', 'a.c*d') is False

    def test_dp_dot_star(self):
        assert dp_match('aa', '.*') is True