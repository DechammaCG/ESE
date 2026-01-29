import pytest
from src.word_occurrence import *

def test_word_occurrence_empty_string():
    assert word_occurrence("") == defaultdict(int)

def test_word_occurrence_single_word():
    occurrence = word_occurrence("single")
    assert len(occurrence) == 1
    assert list(occurrence.values())[0] == 1

def test_word_occurrence_multiple_words():
    occurrence = word_occurrence("hello world hello")
    assert len(occurrence) == 2
    assert list(occurrence.keys()) == ["hello", "world"]
    assert sum(occurrence.values()) == 2

def test_word_occurrence_duplicate_word():
    occurrence = word_occurrence("hello hello world")
    assert len(occurrence) == 2
    assert list(occurrence.keys()) == ["hello", "world"]
    assert sum(occurrence.values()) == 2

def test_word_occurrence_punctuation():
    with pytest.raises(KeyError):
        word_occurrence("hello, world! hello")

def test_word_occurrence_whitespace():
    occurrence = word_occurrence("   hello   world   ")
    assert len(occurrence) == 2
    assert list(occurrence.keys()) == ["hello", "world"]
    assert sum(occurrence.values()) == 2

def test_word_occurrence_non_string_input():
    with pytest.raises(TypeError):
        word_occurrence(123)

def test_word_occurrence_none_input():
    occurrence = word_occurrence(None)
    assert len(occurrence) == 0