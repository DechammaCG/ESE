import pytest
from src.naive_string_search import *

def test_naive_pattern_search():
    assert naive_pattern_search("ABCDEFG", "DE") == [3]
    assert naive_pattern_search("ABAAABCDBBABCDDEBCABC", "ABC") == []

@pytest.mark.parametrize("s, pattern, expected", [
    ("ABCDEFG", "DE", [3]),
    ("ABAAABCDBBABCDDEBCABC", "XYZ", []),
    ("AAAAA", "AAA", [0]),
    ("AAA", "AAA", [0, 1, 2]),
])
def test_naive_pattern_search_edge_cases(s: str, pattern: str, expected: list):
    assert naive_pattern_search(s, pattern) == expected

@pytest.mark.parametrize("s, pattern", [
    ("A", "AA"),
    ("AA", "AA"),
    ("AAAA", ""),
])
def test_naive_pattern_search_empty_pattern(s: str, pattern: str):
    assert naive_pattern_search(s, pattern) == []

def test_naive_pattern_search_with_whitespace(s: str, pattern: str):
    s = s.replace(" ", "")
    assert naive_pattern_search(s, pattern) == [0]

@pytest.mark.parametrize("s, pattern", [
    ("ABCD", "DE"),
    ("ABCDE", "ABC"),
])
def test_naive_pattern_search_mismatched_patterns(s: str, pattern: str):
    assert naive_pattern_search(s, pattern) == []