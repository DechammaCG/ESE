import pytest
from src.word_occurrence import word_occurrence

def test_word_occurrence_complex_string():
    sentence = "a b A b c b d b d e f e g e h e i e j e 0"
    result = word_occurrence(sentence)
    assert result['a'] == 1
    assert result['b'] == 4
    assert result['0'] == 1

def test_word_occurrence_multiple_spaces():
    assert dict(word_occurrence("Two  spaces")) == {'Two': 1, 'spaces': 1}