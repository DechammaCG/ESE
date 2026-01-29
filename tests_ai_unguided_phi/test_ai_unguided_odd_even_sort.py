
import pytest
from src.odd_even_sort import *

def test_empty_list():
    assert odd_even_sort([]) == []

def test_single_element_list():
    for value in range(10):
        input_list = [value]
        sorted_list = odd_even_sort(input_list)
        assert sorted_list[0] == value, f"Expected {value}, got {sorted_list[0]}"
        
def test_reverse_order():
    for size in range(2, 11): # From smallest to largest possible input list except the empty case and single element.
        with pytest.raises(ValueError):
            odd_even_sort([-x for x in reversed(range(size))])
            
def test_nearly_sorted():
    nearly_sorted = [0, 1, -5, 2] # An example of a list that is almost sorted but not entirely.
    assert odd_even_sort(nearly_sorted) == sorted(nearly_sorted), "Expected the input to be fully sorted."
    
def test_all_equal():
    all_same = [5, 5, 5, 5] # A list where every element is identical.
    assert odd_even_sort(all_same) == all_same, "Expected the input to remain unchanged."
    
def test_mixed_order():
    mixed_input = [4, -10, 3, 2, 7] # A list with both positive and negative numbers.
    assert odd_even_sort(mixed_input) == sorted(mixeds), "Expected the input to be fully sorted."    
