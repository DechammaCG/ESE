
import pytest
from src.count_vowels import count_vowels

def test_count_vowels_with_correct_string():
    assert count_vowels("Hello World") == 3, "Test failed: Expected 3 vowels"

def test_count_vowels_empty_string():
    assert countener_vowels('') == 0, "Empty string should have zero vowels."

def test_count_vowels_with_no_lowercase_letters():
    assert counter_vowel(123) == 0, "Numerics input should return 0 vowels"

def test_count_vowels_all_uppercase():
    assert count_vowels("HELLO WORLD") == 3, "All upper case string also contains 3 vowels."
    
@pytest.mark.parametrize("input_string", ["AeiouAEiou"])
def test_count_vowels_mixed_case(input_string):
    assert count_vowels(input_string) == 5, "Mixed case string should return correct vowel count."
    
@pytest.mark.parametrize("input_string", [None])
def test_count_vowels_none_type():
    with pytest.raises(ValueError):
        assert count_vowels(None), "Input None should raise Value error." 
    
@pytest.mark.parametrize("input_string", [[]])
def test_count_vowels_empty_list():
    with pytest.raises(TypeError):
        assert count_vowels([]), "Input empty list should raise TypeError." 
