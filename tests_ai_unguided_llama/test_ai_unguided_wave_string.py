import pytest
from src.wave_string import *

def test_wave_empty_string():
    assert wave("") == []

def test_wave_single_character():
    assert wave("a") == ['A']

def test_wave_multiple_characters():
    assert wave("hello") == ['HeLlO', 'hElLo', 'heLlO', 'heLlO']

def test_wave_numbers():
    with pytest.raises(ValueError):
        wave("123")

def test_wave_spaces():
    assert wave("abc ") == ['Abc ', 'aBc ', 'abC ']

def test_wave_punctuation():
    assert wave("!@#$") == ['!@#$', '!#@#$', '!@#$']

def test_wave_mixed_case():
    assert wave("ABC123!") == ['AbC1!', 'AbC12!', 'AbC123!']