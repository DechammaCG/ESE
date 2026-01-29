import pytest
from src.barcode_validator import get_check_digit, is_valid, get_barcode

def test_check_digit_13():
    assert get_check_digit(8718452538119) == 9

def test_is_valid_true():
    assert is_valid(8718452538119) is True

def test_get_barcode_valid():
    assert get_barcode("8718452538119") == 8718452538119

def test_get_barcode_error():
    with pytest.raises(ValueError):
        get_barcode("dwefgiweuf")