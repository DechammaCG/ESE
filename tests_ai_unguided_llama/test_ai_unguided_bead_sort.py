import pytest
from src.bead_sort import *

def test_bead_sort_valid_input():
    assert bead_sort([6, 11, 12, 4, 1, 5]) == [1, 4, 5, 6, 11, 12]
    assert bead_sort([9, 8, 7, 6, 5, 4 ,3, 2, 1]) == [1, 2, 3, 4, 5, 6, 7, 8, 9]

def test_bead_sort_valid_input_with_zero():
    assert bead_sort([5, 0, 4, 3]) == [0, 3, 4, 5]

def test_bead_sort_valid_input_with_negative_number():
    with pytest.raises(TypeError):
        bead_sort([8, 2, 1])

def test_bead_sort_invalid_input_type():
    with pytest.raises(TypeError):
        bead_sort("Hello world")

def test_bead_sort_empty_sequence():
    assert bead_sort([]) == []

def test_bead_sort_single_element_sequence():
    assert bead_sort([5]) == [5]

def test_bead_sort_duplicate_elements():
    assert bead_sort([3, 2, 1, 4, 5, 6, 7, 8, 9]) == [1, 2, 3, 4, 5, 6, 7, 8, 9]

def test_bead_sort_large_input():
    large_sequence = [i for i in range(100)]
    assert bead_sort(large_sequence) == sorted(large_sequence)

def test_bead_sort_non_integer_elements():
    with pytest.raises(TypeError):
        bead_sort([3.5, 2, 1])

def test_bead_sort_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        bead_sort([0, 0])