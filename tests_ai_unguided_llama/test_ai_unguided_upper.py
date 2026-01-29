from src.upper import *

def test_upper():
    assert upper("hello") == "HELLO"
    assert upper("") == ""
    assert upper("123") == "123"
    assert upper("!@#") == "!@#"

def test_empty_string():
    assert upper("") == ""

def test_non_ascii_characters():
    assert upper("á" + "b" + "c") == "ÁBc"

def test_multiple_letters():
    assert upper("abcdefg") == "ABCDEFG"
    assert upper("xyz") == "XYZ"
    assert upper("abcdeFghIjklmnoPqrstUvwXyZ") == "ABCDEFGHIJKLMNPQRSTUVWXYZ"