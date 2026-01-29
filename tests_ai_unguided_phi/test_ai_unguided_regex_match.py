
import pytest
from src.regex_match import recursive_match, dp_match

def test_recursive_match():
    assert recursive_match("", "") is True
    assert recursive_match("a", "b") is False
    assert recursive_match("abcd", "*") is True
    assert recursive_match("ab*d", "ab*d") is True
    assert recursive_match("abc*de", "abc*de") is True
    assert recursive_match("abbcde", "a.b?e") is False
    assert recursive_match("abcd", "*") is True
    
def test_dp_match():
    assert dp_match("", "") is True
    assert dp_match("a", "") is False
    assert dp_match("ab*d", "abc*de") is True
    assert dp_match("aaabbcdd", ".|.*b..d") is True
    assert dp_match("abcdefghi", "a.c.") is True
    assert dp_match("abcdefghi", "*") is False
    
if __name__ == '__main__0':
    pytest.main()