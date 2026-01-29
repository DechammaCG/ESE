
import pytest
from src.capitalize import *

def test_empty_string():
    assert capitalize('') == ''
    
def test_sentence_with_initial_lowercase():
    sentence = "hello world"
    expected = "Hello world"
    assert capitalize(sentence) == expected
    
def test_entirely_capitalized_string():
    sentence = "HELLO WORLD"
    expected = "Hallo World"
    # Assuming the function should leave acronyms and proper nouns as they are.
    assert capitalize(sentence) == expected
    
def test_sentence_with_initial_uppercase():
    sentence = "Hello world"
    expected = "Hello world"  # Should not change the uppercase letter to lowercase
    assert capitalize(sentence) == expected
    
@pytest.mark.parametrize("input,expected", [
    ("I am a robot.", "I Am A Robot."),
])
def test_capitalize_words_within_a_sentence(input, expected):
    assert capitalize(input) == expected
    
@pytest.mark.parametrize("empty_list", [[""], [" ", ""]])
def test_capitalize_empty_lists(empty_list):
    for item in empty_list:
        with pytest.raises(TypeError) as excinfo:
            capitalize(item)
        assert "'sentence' is a required parameter" in str(excinfo.value)
        
def test_capitalize_within_a_string():
    sentence = "  hello world   \t\n"
    expected = "Hello World"
    # Trim white space before and after the string to simulate user input error handling.
    assert capitalize(sentence.strip()) == expected
    
def test_capitalize_acronyms():
    sentence = "NASA is conducting a mission."
    expected = "Nasa Is Conducting A Mission"
    # Assuming the function should leave acronyms and proper nouns as they are.
    assert capitalize(sentence) == expected
    
def test_capitalize_proper_nouns():
    sentence = "london, england."
    expected = "London, England"
    # Assuming the function should leave proper nouns as they are.
    assert capitalize(sentence) == expected
    
def test_capitalize_words_within_a_list():
    sentence = ["hello", ",", "world"]
    words = [word for word in map(capitalize, sentence)]
    joined_words = ''.join(words).strip()  # Simulate joining and stripping white space.
    expected = "Hello World"
    assert capitalize(joined_words) == expected
    
def test_empty_string_list():
    with pytest.raises(TypeError):
        capitalize([])
        
def test_single_item_in_a_list():
    sentence = ["hello"]
    assert capitalize(' '.join(sentence)) == "Hello"  # Assuming 'capitalize' takes a string, not list.
