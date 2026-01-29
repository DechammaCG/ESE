import pytest
from src.median_of_medians import *

def test_median_of_five():
    assert median_of_five([5, 4, 3, 2]) == 3

def test_median_of_five_empty_list():
    with pytest.raises(IndexError):
        median_of_five([])

def test_median_of_five_single_element_list():
    assert median_of_five([5]) == 5

def test_median_of_medians_no_medians():
    arr = [1, 2]
    assert median_of_medians(arr) == 1

def test_median_of_medians_with_medians():
    arr = [3, 4, 5, 6, 7]
    assert median_of_medians(arr) in [3.5, 4, 5]

def test_median_of_medians_large_list():
    arr = [i for i in range(100)]
    result = median_of_medians(arr)
    assert isinstance(result, int)

def test_quick_select_valid_target():
    arr = [1, 2, 3, 4, 5]
    target = 3
    assert quick_select(arr, target) == 3

def test_quick_select_invalid_target():
    arr = [1, 2, 3, 4, 5]
    target = 10
    assert quick_select(arr, target) == -1

def test_quick_select_empty_list():
    with pytest.raises(IndexError):
        quick_select([], 1)

def test_quick_select_single_element_list():
    arr = [1]
    target = 1
    assert quick_select(arr, target) == 1