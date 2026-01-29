import pytest
from src.reverse_letters import *

def test_reverse_letters_default_length():
    assert reverse_letters("Hello World") == "Hello World"

def test_reverse_letters_length_greater_than_5():
    assert reverse_letters("Hello World", 6) == "Hello dlroW"

def test_reverse_letters_length_equal_to_5():
    assert reverse_letters("Hello World", 5) == "Hel loWorld"

def test_reverse_letters_empty_sentence():
    with pytest.raises(ValueError):
        reverse_letters("")

def test_reverse_letters_single_word():
    assert reverse_letters("hello") == "olleh"

def test_reverse_letters_with_punctuation():
    assert reverse_letters("Hello, world!") == "Hello, dlrow!"

def test_reverse_letters_length_greater_than_5_with_multiple_words():
    assert reverse_letters("This is a very long sentence", 6) == "sihT si a yerl tneces"

def test_reverse_letters_non_string_input():
    with pytest.raises(TypeError):
        reverse_letters(123)

def test_reverse_letters_length_less_than_0():
    with pytest.raises(ValueError):
        reverse_letters("", -1)