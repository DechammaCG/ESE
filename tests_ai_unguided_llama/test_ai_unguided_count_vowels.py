import pytest
from src.count_vowels import *

def test_count_vowels_valid_string():
    assert count_vowels("Hello World") == 3

def test_count_vowels_invalid_input_type():
    with pytest.raises(ValueError):
        count_vowels(123)

def test_count_vowels_empty_string():
    assert count_vowels("") == 0

def test_count_vowels_single_character():
    assert count_vowels("a") == 1

def test_count_vowels_no_vowels():
    assert count_vowels("!@#$") == 0

def test_count_vowels_all_vowels():
    assert count_vowels("aeiouAEIOU") == 10