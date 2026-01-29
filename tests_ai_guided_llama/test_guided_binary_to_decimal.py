import pytest
from src.binary_to_decimal import bin_to_decimal

def test_bin_to_decimal_positive():
    assert bin_to_decimal("101") == 5
    assert bin_to_decimal("1111") == 15

def test_bin_to_decimal_negative():
    assert bin_to_decimal("-101") == -5

def test_bin_to_decimal_errors():
    with pytest.raises(ValueError, match="Empty string"):
        bin_to_decimal("")
    with pytest.raises(ValueError, match="Non-binary value"):
        bin_to_decimal("102")