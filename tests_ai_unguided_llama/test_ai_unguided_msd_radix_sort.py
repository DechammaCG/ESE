import pytest
from src.msd_radix_sort import *

def test_ms_d_radix_sort():
    assert msd_radix_sort([40, 12, 1, 100, 4]) == [1, 4, 12, 40, 100]
    assert msd_radix_sort([]) == []
    assert msd_radix_sort([123, 345, 123, 80]) == [80, 123, 123, 345]
    assert msd_radix_sort([1209, 834598, 1, 540402, 45]) == [1, 45, 1209, 540402, 834598]

def test_min_value_error():
    with pytest.raises(ValueError):
        msd_radix_sort([-1, 34, 45])

def test_msd_radix_sort_inplace_empty_list():
    lst = []
    msd_radix_sort_inplace(lst)
    assert lst == []

def test_msd_radix_sort_inplace_single_element():
    lst = [5]
    msd_radix_sort_inplace(lst)
    assert lst == [5]

def test_msd_radax_sort_inplace_sorted_list():
    lst = [1, 2, 3, 4, 5]
    msd_radix_sort_inplace(lst)
    assert lst == [1, 2, 3, 4, 5]

def test_msd_radix_sort_inplace_unsorted_list():
    lst = [5, 2, 8, 12, 3]
    msd_radix_sort_inplace(lst)
    assert lst == [2, 3, 5, 8, 12]

def test_msd_radix_sort_inplace_negative_number():
    with pytest.raises(ValueError):
        msd_radix_sort_inplace([-1, 34, 45])

def test_msd_radax_sort_inplace_zero():
    lst = [0, 2, 1, 3, 12, 4, 90, 54, 2323, 756]
    _msd_radix_sort_inplace(lst, 2, 4, 7)
    assert lst == [0, 1, 2, 3, 4, 12, 54, 90, 2323, 756]

def test_msd_radax_sort_empty_zero_list():
    lst = []
    _msd_radix_sort_inplace(lst, 2, 4, 7)
    assert lst == []