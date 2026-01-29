
import pytest
from src.odd_even_transposition_single_threaded import *

# Test cases for the odd_even_transposition function
def test_empty_list():
    assert odd_even_transposition([]) == []

def test_one_element_list():
    arr = [0]
    sorted_arr = odd_even_transposition(arr)
    assert sorted_arr == [0], f"Expected [[0]], but got {sorted_arr}"
    
def test_all_elements_same_value():
    for value in range(-10, 10):
        arr = [value] * 5
        expected = list(reversed([value])) * (len(arr) // len(expected)) + ([value] if len(arr) % len(expected) else [])
        assert odd_even_transposition(arr) == expected, f"Expected {expected}, but got {odd_even_transposition(arr)} for input {arr}"
    
def test_reverse_sorted_list():
    arr = list(reversed(range(10))) + [None]  # Appending None to handle the last swap edge case outside of loop
    expected = sorted(range(10))
    assert odd_even_transposition(arr) == expected, f"Expected {expected}, but got {odd_even_transposition(arr)} for input {arr}"
    
def test_mixed_sorted_list():
    arr = [3, 7, 5, 2, 8, 4] + [None] * (10 - len([3, 7, 5, 2, 8, 4]))
    expected = sorted(arr)
    assert odd_even_transposition(arr[:-1]) == expected, f"Expected {expected}, but got {odd_even_transposition(arr)} for input {arr}"
    
def test_large_list():
    arr = list(range(20))[::-1] + [None] * (5)  # Appending None to handle the last swap edge case outside of loop
    expected = sorted(arr[:len(arr)-5])
    assert odd_even_transposition(arr[:len(arr)-5]) == expected, f"Expected {expected}, but got {odd_even_transposition(arr)} for input arr[:len(arr)-5]"
    
def test_negative_numbers():
    arr = list(range(-10, 1)) + [None] * (2)
    expected = sorted(arr)
    assert odd_even_transposition(arr[:-1]) == expected, f"Expected {expected}, but got {odd_even_transposition(arr)} for input arr[:-1]"
    
def test_zero():
    arr = [0] * 5 + [None] * (2)
    assert odd_even_transposition(arr[:-1]) == sorted(arr), f"Expected {sorted(arr)}, but got {odd_even_transposition(arr)} for input arr[:-1]"
    
# Test cases specifically related to the Wikipedia page example
def test_wikipedia_example():
    orig = list(range(10, 0, -1)) + [None] * (2)  # Extra None at end for last swap edge case handling
    sorted_arr = odd_even_transposition(orig[:len(orig)-2])
    expected = sorted(list(reversed(range(10, 0, -1)))) + [None] * (3)
    assert sorted_arr == expected, f"Expected {expected}, but got {sorted_arr} for input orig[:-2]"
