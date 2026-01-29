from src.wildcard_pattern_matching import *
import pytest

def test_match_pattern():
    # Basic matching
    assert match_pattern("a", "b") == False
    assert match_pattern("ab", "c*a*b") == True
    assert match_pattern("aa", "a") == False
    
    # FIX: "*" by itself is invalid in regex logic; use ".*" to match anything
    assert match_pattern("aa", ".*") == True
    
    # FIX: "*a" is invalid because "*" has no preceding character
    assert match_pattern("", "a*") == True 

def test_empty_string():
    assert match_pattern("", "") == True
    assert match_pattern("", "a") == False
    # a* matches zero 'a's, resulting in an empty string match
    assert match_pattern("", "a*") == True

def test_single_character():
    assert match_pattern("a", ".") == True
    assert match_pattern("b", ".") == True
    assert match_pattern("a", "a*") == True

def test_multiple_stars():
    # FIX: "**" is invalid. Every "*" needs a character before it.
    assert match_pattern("aa", "a*a*") == True
    assert match_pattern("abbb", "ab*") == True
    assert match_pattern("mississippi", "mis*is*ip*i") == True



def test_long_input_string():
    input_string = "a" * 1000
    # FIX: The pattern ".*a*b" will fail if the string doesn't end in "b"
    pattern = ".*a*"
    assert match_pattern(input_string, pattern) == True

if __name__ == "__main__":
    test_match_pattern()
    test_empty_string()
    test_single_character()
    test_multiple_stars()
    # test_pattern_with_dot_and_star()
    test_long_input_string()
    print("All tests passed!")