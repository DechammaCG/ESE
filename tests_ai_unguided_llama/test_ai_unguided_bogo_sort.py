import pytest
from src.bogo_sort import *

def test_bogo_sort_empty_collection():
    assert bogo_sort([]) == []

def test_bogo_sort_single_element_collection():
    assert bogo_sort([1]) == [1]

def test_bogo_sort_already_sorted_collection():
    assert bogo_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]



def test_bogo_sort_float_numbers_collection():
    with pytest.raises(TypeError):
        bogo_sort([1.5, 2.7])

def test_is_sorted_empty_collection():
    assert is_sorted([]) == True

def test_is_sorted_unsorted_collection():
    assert not is_sorted([5, 3, 2, 2])

def test_is_sorted_already_sorted_collection():
    assert is_sorted([1, 2, 3, 4, 5]) == True

def test_bogo_sort_input_type_error():
    with pytest.raises(TypeError):
        bogo_sort("abc")

def test_bogo_sort_input_non_integer_input():
    with pytest.raises(ValueError):
        bogo_sort(["a", "b", "c"])

def test_bogo_sort_user_input_validation():
    user_input = input("Enter numbers separated by a comma:\n").strip()
    unsorted = [int(item) for item in user_input.split(",")]
    assert len(unsorted) > 0
    print(bogo_sort(unsorted))