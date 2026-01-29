import pytest
from src.is_isogram import is_isogram

def test_isogram_true():
    assert is_isogram('Uncopyrightable') is True

def test_isogram_false():
    assert is_isogram('allowance') is False

def test_isogram_invalid_input():
    with pytest.raises(ValueError):
        is_isogram('copy1')