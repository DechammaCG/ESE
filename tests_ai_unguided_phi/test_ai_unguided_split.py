
import pytest
from src.split import *

def test_split_empty_string():
    assert split("") == []
    
def test_split_single_character_no_separator():
    assert split("a") == ["a"]
    
def test_split_multiple_characters_with_space():
    assert split("hello world", " ") == ["hello", "world"]
    
def test_split_string_without_spaces():
    with pytest.raises(ValueError):
        split("helloworld")
        
@pytest.mark.parametrize("separator, expected_result", [
    (" ", ["hello", "world"]),  # Separator is space
    (",", ["hello", "world"])   # Separator is comma
])
def test_split_with_different_separators(separator, expected_result):
    assert split("hello world", separator) == expected_result
    
def test_empty_string_with_no_arguments():
    assert split() == []
    
def test_single_character_without_argument():
    with pytest.raises(TypeError):
        # Expecting type error as string is required and not provided
        split("a")
        
@pytest.mark.parametrize("empty_string, empty_separator", [
    ("", ""),  # Both inputs are empty strings which should raise a ValueError
    (" ", "")   # Separator without string input
])
def test_invalid_inputs(empty_string, empty_separator):
    with pytest.raises(ValueError):
        split(empty_string, empty_separator)
        
@pytest.mark.parametrize("non_string_type", [123, 456.789])
def test_inputs_types(non_string_type):
    with pytest.raises(TypeError):
        # Expecting TypeError as input should be string and not provided/int or float
        split(non_string_type)
        
@pytest.mark.parametrize("string, expected", [
    ("hello world   ", ["hello", "world"]),  # Extra spaces at the end of a word
    ("one     two three", ["one", "two", "three"])  # Multiple consecutive separators (spaces)
])
def test_extra_space(string, expected):
    assert split(string) == expected
    
@pytest.mark.parametrize("consecutive_separator", ['', ' ', '\t'])
def test_empty_or_whitespace_as_separator(consecutive_separator):
    with pytest.raises(ValueError):
        split("hello world", consecutive_separator)
