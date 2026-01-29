
import pytest
from src.alternative_string_arrange import alternative_string_arrange

def test_equal_length():
    assert alternative_string_arrange("ABC", "DEF") == "ADBECF"
    
def test_first_str_longer():
    assert alternative_string_arrange("ABCD", "EFG") == "AEBFDCG"
    
def test_second_str_longer():
    with pytest.raises(IndexError):
        _ = alternative_string_arrange("ABC", "DEFGH")
        
def test_empty_strings():
    assert alternative_string_arrange("", "") == ""
    
def test_single_char_first_str():
    assert alternative_string_arrange("A", "B") == "AB"
    
def test_single_char_second_str():
    assert alternative_string_arrange("B", "A") == "BA"
    
def test_more_than_10_chars():
    long_first = 'A' * 20
    short_second = 'B'
    expected = 'ABBB...AAAAAAAAAA' # Concatenate first string and some of the second, alternating as per rules
    assert alternative_string_arrange(long_first, short_second) == expected[:len(expected)-10] + long_first[10:]
