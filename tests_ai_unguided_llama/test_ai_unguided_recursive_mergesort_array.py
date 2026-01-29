import pytest
from src.recursive_mergesort_array import *

def test_merge_empty_array():
    assert merge([]) == []

def test_merge_single_element():
    assert merge([5]) == [5]

def test_merge_two_elements():
    assert merge([3, 1]) == [1, 3]

def test_merge_large_array():
    array = list(range(100))
    expected_result = sorted(array)
    actual_result = merge(array)
    assert actual_result == expected_result

def test_merge_left_over_elements():
    array = [5, 2, 8]
    expected_result = [2, 5, 8]
    actual_result = merge(array)
    assert actual_result == expected_result

def test_merge_right_over_elements():
    array = [3, 1, 4]
    expected_result = [1, 3, 4]
    actual_result = merge(array)
    assert actual_result == expected_result

def test_merge_mismatched_left_and_right_lengths():
    array = [1, 2, 3, 4]
    with pytest.raises(IndexError):
        merge(array)

def test_merge_negative_elements():
    with pytest.raises(ValueError):
        merge([-1, 2])

def test_merge_non_numeric_elements():
    with pytest.raises(TypeError):
        merge(['a', 'b'])