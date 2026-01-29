import pytest
from src.capitalize import *

def test_capitalize_empty_string():
    assert capitalize("") == ""

def test_capitalize_single_character():
    assert capitalize("a") == "A"

def test_capitalize_lowercase_letters():
    assert capitalize("hello world") == "Hello World"

def test_capitalize_multiple_words():
    assert capitalize("this is a test") == "This Is A Test"

def test_capitalize_punctuation_at_end():
    assert capitalize("hello!") == "Hello!"

def test_capitalize_punctuation_at_beginning():
    with pytest.raises(ValueError):
        capitalize("!hello")

def test_capitalize_non_string_input():
    with pytest.raises(TypeError):
        capitalize(123)

def test_capitalize_none_input():
    with pytest.raises(TypeError):
        capitalize(None)