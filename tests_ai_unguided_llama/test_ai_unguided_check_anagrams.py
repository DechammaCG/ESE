import pytest
from src.check_anagrams import *

def test_check_anagrams_valid_input():
    assert check_anagrams('listen', 'silent') == True
    assert check_anagrams('hello', 'world') == False

def test_check_anagrams_invalid_input_length():
    with pytest.raises(TypeError):
        check_anagrams('abc', 123)

def test_check_anagrams_invalid_input_type():
    with pytest.raises(TypeError):
        check_anagrams(123, 'abc')

def test_check_anagrams_empty_strings():
    assert check_anagrams('', '') == True
    assert check_anagrams('', 'abc') == False

def test_check_anagrams_single_character_strings():
    assert check_anagrams('a', 'a') == True
    assert check_anagrams('a', 'b') == False

def test_check_anagrams_non_alphanumeric_characters():
    with pytest.raises(TypeError):
        check_anagrams('hello123!', 'world')

def test_check_anagrams_spaces_and_punctuation():
    assert check_anagrams('hello world', 'world hello') == True
    assert check_anagrams('hello world', 'goodbye world') == False