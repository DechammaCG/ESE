import pytest
from src.remove_duplicate import *

def test_remove_duplicates_empty_sentence():
    assert remove_duplicates("") == ""

def test_remove_duplicates_single_word():
    assert remove_duplicates("hello") == "hello"

def test_remove_duplicates_multiple_words():
    assert remove_duplicates("hello world hello") == "hello world"

def test_remove_duplicates_duplicate_words():
    assert remove_duplicates("hello hello world world") == "hello world"

def test_remove_duplicates_punctuation():
    assert remove_duplicates("hello, world! world?") == "world"

def test_remove_duplicates_special_chars():
    assert remove_duplicates("!@#$%^&*()") == ""

def test_remove_duplicates_case_insensitive():
    assert remove_duplicates("Hello WORLD") == "Hello WORLD"

def test_remove_duplicates_non_string_input():
    with pytest.raises(TypeError):
        remove_duplicates(123)