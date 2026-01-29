import pytest
from src.count_vowels import count_vowels

def test_count_vowels_basic():
    assert count_vowels("hello") == 2
    assert count_vowels("aeiou") == 5

def test_count_vowels_mixed_case():
    assert count_vowels("PyThOn") == 1
    assert count_vowels("AEIOU") == 5

def test_count_vowels_empty():
    assert count_vowels("") == 0

def test_count_vowels_invalid_input():
    with pytest.raises(ValueError, match="Input must be a string"):
        count_vowels(123)