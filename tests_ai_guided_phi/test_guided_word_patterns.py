import pytest
from src.word_patterns import get_word_pattern

def test_basic_word_patterns():
    # 'HELLO' -> H:0, E:1, L:2, L:2, O:3
    assert get_word_pattern("HELLO") == "0.1.2.2.3"
    # 'APPLE' -> A:0, P:1, P:1, L:2, E:3
    assert get_word_pattern("APPLE") == "0.1.1.2.3"
    # 'A' -> A:0
    assert get_word_pattern("A") == "0"

def test_case_insensitivity():
    # The algorithm should treat 'apple' and 'APPLE' the same
    assert get_word_pattern("apple") == "0.1.1.2.3"
    assert get_word_pattern("aPpLe") == "0.1.1.2.3"

def test_repeated_characters():
    # All same letters: 'AAAA' -> 0.0.0.0
    assert get_word_pattern("AAAA") == "0.0.0.0"
    # Alternating: 'AB AB' -> 0.1.0.1
    assert get_word_pattern("abab") == "0.1.0.1"

def test_empty_string():
    # An empty string should return an empty join result
    assert get_word_pattern("") == ""

def test_non_alphabetical_characters():
    # The current logic processes any character given to it
    assert get_word_pattern("1212") == "0.1.0.1"
    assert get_word_pattern("!-!") == "0.1.0"