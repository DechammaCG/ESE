import pytest
from src.reverse_words import *

def test_reverse_words_empty_string():
    assert reverse_words("") == ""

def test_reverse_words_single_word():
    assert reverse_words("hello") == "hello"

def test_reverse_words_multiple_words():
    assert reverse_words("hello world python") == "world python hello"

def test_reverse_words_punctuation():
    assert reverse_words("hello, world! python?") == ",? world! python?"

def test_reverse_words_empty_line():
    with pytest.raises(ValueError):
        reverse_words("\n")

def test_reverse_words_non_string_input():
    with pytest.raises(TypeError):
        reverse_words(123)