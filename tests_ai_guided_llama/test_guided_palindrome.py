from src.palindrome import *
import pytest

def test_palindrome_slice():
    assert "MALAYALAM" == "MALAYALAM"[::-1]
    assert "rotor" == "rotor"[::-1]
    assert "level" == "level"[::-1]

@pytest.mark.parametrize("s, expected", [
    ("MALAYALAM", True),
    ("String", False),
    ("rotor", True),
    ("level", True),
    ("A", True),
    ("BB", True),
    ("ABC", False),
    ("amanaplanacanalpanama", True),
    ("abcdba", False),
    ("AB", False),
])
def test_is_palindrome_slice(s, expected):
    assert is_palindrome_slice(s) == expected

@pytest.mark.parametrize("s, expected", [
    ("MALAYALAM", True),
    ("String", False),
    ("rotor", True),
    ("level", True),
    ("A", True),
    ("BB", True),
    ("ABC", False),
])
def test_is_palindrome(s, expected):
    assert is_palindrome(s) == expected

@pytest.mark.parametrize("s, expected", [
    ("amanaplanacanalpanama", True),
    ("abcdba", False),
    ("AB", False),
])
def test_is_palindrome_recursive(s, expected):
    assert is_palindrome_recursive(s) == expected

@pytest.mark.parametrize("s, expected", [
    ("amanaplanacanalpanama", True),
    ("abcdba", False),
    ("AB", False),
])
def test_is_palindrome_traversal(s, expected):
    assert is_palindrome_traversal(s) == expected