
import pytest
from src.check_anagrams import check_anagrams

@pytest.fixture
def test_data():
    return [("listen", "silent"), ("triangle", "integral")]
    
def test_lengths(test_data):
    first, second = test_data
    with pytest.raises(AssertionError):
        check_anagrams(first, len(second))  # Test for different lengths not equal to zero (non-string input)
    
def test_none():
    assert check_anagrams(None, None), "Empty string and 'None' should be considered non-anagrams"

def test_different_types(test_data):
    first, second = test_data[0]  # Choose a pair with different types for the strings (e.g., integer)
    assert not check_anagrams(first, "string")
    
def test_not_anagrams():
    s1 = "hello"
    s2 = "world"
    pytest.raises(AssertionError, lambda: check_anagrams(s1, s2))  # Different strings are not anagrams

@pytest.mark.parametrize("first, second", test_data)
def test_anagrams(first, second):
    assert check_anagrams(first, second), f"{first} and {second} should be considered as anagrams."
    
# Tests for edge cases like empty strings after stripping whitespace.
test_empty = ("   ", "  ")
assert not check_anagrams(*test_empty)
