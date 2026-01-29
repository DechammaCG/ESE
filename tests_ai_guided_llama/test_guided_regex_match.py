from src.regex_match import recursive_match, dp_match
import pytest

def test_dp_match():
    text = "aa"
    pattern = "*"
    assert dp_match(text, pattern) == True

def test_dp_match_2():
    text = "cb"
    pattern = "?a"
    assert dp_match(text, pattern) == False

def test_dp_match_3():
    text = "acdcb"
    pattern = "*cdcb"
    assert dp_match(text, pattern) == True

def test_recursive_match():
    text = "aa"
    pattern = "*"
    assert recursive_match(text, pattern) == True

def test_recursive_match_2():
    text = "a"
    pattern = "."
    assert recursive_match(text, pattern) == False

def test_recursive_match_3():
    text = ""
    pattern = "a"
    assert recursive_match(text, pattern) == True