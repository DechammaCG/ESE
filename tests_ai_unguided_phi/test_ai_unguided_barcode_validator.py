
import pytest
from src.barcode_validator import get_check_digit, is_valid

def test_get_check_digit():
    assert get_check_digit(12345678901) == (10 - ((1*3 + 2*6 + 3*9 + 4*2 + 5*7 + 6*8 + 7*1) % 10)) % 10
    assert get_check_digit(123456789) == (10 - ((1*3 + 2*6 + 3*9 + 4*2 + 5*7 + 6*8))) % 10
    
def test_is_valid():
    assert is_valid(123456789012) == True
    assert is_valid(12345678901a) == False
    assert is_valid(-123456789012) == False
    assert is_valid("abcdef") == False
    
def test_get_barcode():
    with pytest.raises(ValueError):
        get_barcode("abcd")  # non-numeric input containing alphabetic characters should raise ValueError
        
if __name__ == "__main__":
    pytest.main()
