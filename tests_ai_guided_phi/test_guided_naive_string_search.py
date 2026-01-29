import pytest
from src.naive_string_search import naive_pattern_search

def test_naive_multiple_occurrences():
    assert naive_pattern_search("ABAAABCDBBABCDDEBCABC", "ABC") == [4, 10, 18]

def test_naive_pattern_longer_than_string():
    assert naive_pattern_search("ABC", "ABAAABCDBBABCDDEBCABC") == []

def test_naive_empty_string():
    assert naive_pattern_search("", "ABC") == []

def test_naive_exact_match():
    assert naive_pattern_search("TEST", "TEST") == [0]

def test_naive_match_at_end():
    assert naive_pattern_search("ABCDEGFTEST", "TEST") == [7]