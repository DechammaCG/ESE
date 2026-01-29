from src.is_isogram import *

def test_is_isogram():
    assert is_isogram('') == False
    assert is_isogram('a') == True
    assert is_isogram('aa') == False
    assert is_isogram('hello') == False
    assert is_isogram('isogram') == False
    assert is_isogram('abcde') == True

def test_input_validation():
    with pytest.raises(ValueError):
        is_isogram('123')

def test_case_insensitivity():
    assert is_isogram('A') == True
    assert is_isogram('aBcD') == False
    assert is_isogram('AbCdE') == True

def test_non_string_inputs():
    with pytest.raises(TypeError):
        is_isogram(123)

def test_empty_input():
    assert is_isogram('') == False

def test_long_strings():
    input_str = 'abcdefghijklmnopqrstuvwxyz' * 1000
    assert is_isogram(input_str) == False

def test_non_english_alphabet_characters():
    with pytest.raises(ValueError):
        is_isogram('abc def')

def test_multiple_consecutive_characters():
    assert is_isogram('aa') == False

def test_single_character_string():
    input_str = 'a'
    assert is_isogram(input_str) == True