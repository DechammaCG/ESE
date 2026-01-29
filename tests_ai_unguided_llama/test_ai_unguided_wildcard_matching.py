from src.wildcard_matching import *

def test_is_match():
    assert is_match("aa", "*") == True
    assert is_match("a", "?") == True
    assert is_match("b", ".") == False
    assert is_match("*", "") == True
    assert is_match("", "*") == False

def test_multiple_strings():
    assert is_match("aabbb", ".*b.") == True
    assert is_match("aaabbb", "a\*b.") == True
    assert is_match("abcde", "**c\d*e") == True
    assert is_match("ab", "\*b") == True

def test_pattern_with_query():
    assert is_match("ab?", "*b") == False
    assert is_match("a*b", "a\*.*") == False

def test_edge_cases():
    assert is_match("", "") == True
    assert is_match("*", "") == True

def test_invalid_input():
    with pytest.raises(TypeError):
        is_match([1, 2, 3], "ab")
    with pytest.raises(ValueError):
        is_match("a", "")

def test_matches_with_star_at_end():
    assert is_match("abc", "*c") == False
    assert is_match("abc", "a*c") == True

def test_matches_with_multiple_stars():
    assert is_match("aa", "**") == False
    assert is_match("*", "a*a") == False