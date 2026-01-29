import pytest
from src.split import *

def test_split_empty_string():
    assert split("") == []

def test_split_single_character():
    with pytest.raises(TypeError):
        split("a")

def test_split_multiple_characters():
    assert split("hello world") == ["hello", "world"]

def test_split_with_separator():
    assert split("apple,banana,orange") == ["apple", "banana", "orange"]

def test_split_without_separator():
    with pytest.raises(ValueError):
        split("hello", ",")

def test_split_invalid_separator():
    with pytest.raises(TypeError):
        split("hello", 123)

def test_split_empty_string_with_separator():
    assert split("", ",") == []

def test_split_single_character_with_separator():
    with pytest.raises(TypeError):
        split("a", ",")

def test_split_multiple_characters_with_separator():
    assert split("apple,banana,orange", ",") == ["apple", "banana", "orange"]

def test_split_with_invalid_separator_type():
    with pytest.raises(TypeError):
        split("hello", {"sep": ","})

def test_split_with_none_value():
    with pytest.raises(TypeError):
        split("hello", None)

def test_split_with_none_string():
    with pytest.raises(TypeError):
        split(None, ",")

def test_split_with_empty_separator():
    assert split("hello", "") == ["hello"]