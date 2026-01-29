
import pytest
from src.word_occurrence import *

def test_empty_string():
    assert word_occurrence('') == defaultdict(int, {}), "Test case for empty string input failed"
    
def test_single_word():
    sentence = 'Hello'
    expected = {'Hello': 1}
    actual = dict(word_occurrence(sentence))
    assert actual == expected, f"Expected {expected}, got {actual}"
    
@pytest.mark.parametrize("input_string", [
    (""),
    ("a"),
    ("abc")
])
def test_word_occurrence(input_string):
    result = word_occurrence(input_string)
    assert len(result) == (1 if input_string else 0), f"Expected {expected} occurrences, got {len(result)} for '{input_string}'."
    
def test_sentence():
    sentence = 'INPUT STRING'
    expected = {'INPUT': 1, 'STRING': 1}
    result = dict(word_occurrence(sentence))
    assert set(expected.keys()) == set(result.keys()), f"Expected {set(expected)}, got {set(result)}."
    
def test_duplicate_words():
    sentence = 'In INPUT and in STRING'
    expected = {'INPUT': 2, 'and': 1, 'in': 2, 'STRING': 1}
    result = dict(word_occurrence(sentence))
    assert set(expected.keys()) == set(result.keys()), f"Expected {set(expected)}, got {set(result)}."
    
def test_capitalization():
    sentence = 'INPUT String and STRING'
    expected = {'INPUT': 1, 'String': 2, 'and': 1}
    result = dict(word_occurrence(sentence))
    assert set(expected.keys()) == set(result.keys()), f"Expected {set(expected)}, got {set(result)}."
    
def test_punctuation():
    sentence = 'INPUT, String!'  # Assuming punctuation should be ignored and not counted as words
    expected = {'INPUT': 1, 'String': 1}
    result = dict(word_occurrence(sentence))
    assert set(expected.keys()) == set(result.keys()), f"Expected {set(expected)}, got {set(result)}."
