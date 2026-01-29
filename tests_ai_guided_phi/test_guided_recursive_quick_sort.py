import pytest
from src.recursive_quick_sort import quick_sort

def test_recursive_quick_sort_integers():
    assert quick_sort([2, 1, 0]) == [0, 1, 2]

def test_recursive_quick_sort_floats():
    assert quick_sort([2.2, 1.1, 0]) == [0, 1.1, 2.2]

def test_recursive_quick_sort_string():
    # Testing the string 'quick_sort' as seen in doctest
    data = "quick_sort"
    assert "".join(quick_sort(list(data))) == "".join(sorted(data))