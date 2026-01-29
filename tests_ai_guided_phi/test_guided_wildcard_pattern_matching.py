import pytest
from src.wildcard_pattern_matching import match_pattern

def test_match_star_pattern():
    assert match_pattern("aab", "c*a*b") is True

def test_match_invalid_star_start():
    assert match_pattern("dabc", "*abc") is False

def test_match_length_mismatch():
    assert match_pattern("aaa", "aa") is False

def test_match_dot_wildcard():
    assert match_pattern("aaa", "a.a") is True

def test_match_partial_star():
    assert match_pattern("aaab", "aa*") is False

def test_match_global_wildcard():
    assert match_pattern("aaab", ".*") is True

def test_match_char_mismatch():
    assert match_pattern("a", "bbbb") is False

def test_match_empty_string_pattern_chars():
    assert match_pattern("", "bbbb") is False

def test_match_char_empty_pattern():
    assert match_pattern("a", "") is False

def test_match_both_empty():
    assert match_pattern("", "") is True