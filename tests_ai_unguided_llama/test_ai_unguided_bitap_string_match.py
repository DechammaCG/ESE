import pytest
from src.bitap_string_match import *

def test_bitap_string_match_found():
    assert bitap_string_match("hello world", "world") == 6

def test_bitap_string_match_not_found():
    assert bitap_string_match("hello world", "foo") == -1

def test_bitap_string_match_empty_pattern():
    assert bitap_string_match("", "") == 0

def test_bitap_string_match_longer_pattern():
    assert bitap_string_match("abcdefghijklmnopqrstuvwxyz", "z") == -1

def test_bitap_string_match_single_character_pattern():
    assert bitap_string_match("hello world", "w") == 11

def test_bitap_string_match_multiple_characters_pattern():
    assert bitap_string_match("hello world", "wor") == 6

def test_bitap_string_match_same_characters_pattern():
    assert bitap_string_match("hello world", "lll") == -1

def test_bitap_string_match_non_alphabetic_character_in_pattern():
    with pytest.raises(ValueError):
        bitap_string_match("hello world", "!")

def test_bitap_string_match_non_alphabetic_character_in_text():
    with pytest.raises(ValueError):
        bitap_string_match("hello! world", "world")