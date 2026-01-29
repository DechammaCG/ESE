from src.regex_match import *

def test_recursive_match():
    assert recursive_match("a", "b") == False
    assert recursive_match("", "") == True
    assert recursive_match("a", ".") == True
    assert recursive_match("ab", "*") == True
    assert recursive_match("a", "*") == True

def test_dp_match():
    assert dp_match("a", "b") == False
    assert dp_match("", "") == True
    assert dp_match("a", ".") == True
    assert dp_match("ab", "*") == True
    assert dp_match("a", "*") == True
    assert dp_match("aa", "*") == True

def test_edge_cases():
    assert recursive_match("a", "*") == True
    assert dp_match("a", "*") == True

def test_invalid_inputs():
    assert recursive_match(None, "b") == False
    assert dp_match(None, "b") == False