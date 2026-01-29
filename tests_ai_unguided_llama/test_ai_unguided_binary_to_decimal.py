from src.binary_to_decimal import *

def test_bin_to_decimal_valid_binary():
    assert bin_to_decimal("101") == 5
    assert bin_to_decimal("-101") == -5
    assert bin_to_decimal("1001") == 9
    assert bin_to_decimal("-1001") == -9

def test_bin_to_decimal_invalid_input():
    with pytest.raises(ValueError):
        bin_to_decimal("")
    with pytest.raises(ValueError):
        bin_to_decimal("123")
    with pytest.raises(ValueError):
        bin_to_decimal("-abc")

def test_bin_to_decimal_edge_cases():
    assert bin_to_decimal("1") == 1
    assert bin_to_decimal("0") == 0
    assert bin_to_decimal("11") == 3
    assert bin_to_decimal("111") == 7

def test_bin_to_decimal_negative_number_zero_boundary():
    assert bin_to_decimal("-100") == -64
    assert bin_to_decimal("000") == 0