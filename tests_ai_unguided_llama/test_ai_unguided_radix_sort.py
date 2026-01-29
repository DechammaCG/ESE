import pytest
from src.radix_sort import *

def test_radix_sort_empty_list():
    assert radix_sort([]) == []

def test_radix_sort_single_element():
    assert radix_sort([5]) == [5]

def test_radix_sort_already_sorted():
    assert radix_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

def test_radix_sort_reverse_sorted():
    assert radix_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_radix_sort_duplicates():
    assert radix_sort([1, 2, 2, 3, 3, 3]) == [1, 2, 2, 3, 3, 3]

def test_radix_sort_negative_numbers():
    with pytest.raises(ValueError):
        radix_sort([-1, 0, 1])

def test_radix_sort_zero():
    assert radix_sort([0]) == [0]