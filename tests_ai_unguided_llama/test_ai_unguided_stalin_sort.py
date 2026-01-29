import pytest
from src.stalin_sort import *

def test_stalin_sort_valid_input():
    input_list = [5, 2, 8, 3, 1]
    expected_output = [5, 2, 8, 3, 1]
    assert stalin_sort(input_list) == expected_output

def test_stalin_sort_single_element_list():
    input_list = [5]
    expected_output = [5]
    assert stalin_sort(input_list) == expected_output

def test_stalin_sort_empty_list():
    input_list = []
    with pytest.raises(IndexError):
        stalin_sort(input_list)

def test_stalin_sort_duplicate_elements():
    input_list = [1, 2, 2, 3, 4]
    expected_output = [1, 2, 2, 3, 4]
    assert stalin_sort(input_list) == expected_output

def test_stalin_sort_negative_numbers():
    input_list = [-5, -2, -8, -3, -1]
    expected_output = []
    assert stalin_sort(input_list) == expected_output

def test_stalin_sort_zero_element():
    input_list = [0, 2, 8, 3, 1]
    expected_output = [0]
    assert stalin_sort(input_list) == expected_output