import pytest
from src.capitalize import capitalize

def test_capitalize_standard():
    assert capitalize("hello world") == 'Hello world'

def test_capitalize_numbers():
    assert capitalize("123 hello world") == '123 hello world'

def test_capitalize_empty():
    assert capitalize("") == ""