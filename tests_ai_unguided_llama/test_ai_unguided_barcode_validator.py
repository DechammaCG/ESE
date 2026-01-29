import pytest
from src.barcode_validator import *

def test_get_check_digit():
    assert get_check_digit(1234567890123) == 1
    assert get_check_digit(9876543210987) == 9
    assert get_check_digit(1111111111111) == 0

def test_is_valid_barcode_length():
    with pytest.raises(ValueError):
        is_valid("abc")
    with pytest.raises(ValueError):
        is_valid("")
    assert is_valid(1234567890123)
    with pytest.raises(ValueError):
        is_valid(-1234567890123)

def test_get_barcode():
    barcode = "1234567890123"
    assert get_barcode(barcode) == 1234567890123
    with pytest.raises(ValueError):
        get_barcode("abc")
    with pytest.raises(ValueError):
        get_barcode("")
    with pytest.raises(ValueError):
        get_barcode("-1234567890123")

def test_get_barcode_invalid_input():
    barcode = "a"
    with pytest.raises(ValueError) as e:
        get_barcode(barcode)
    assert str(e.value) == "Barcode 'abc' has alphabetic characters."

def test_get_barcode_negative_value():
    barcode = "-1234567890123"
    with pytest.raises(ValueError) as e:
        get_barcode(barcode)
    assert str(e.value) == "The entered barcode has a negative value. Try again."