from src.quick_sort import quick_sort
import pytest

def test_recursive_quick_sort_integers():
    assert quick_sort([2, 1, 0]) == [0, 1, 2]  # Hits line 16: list comprehension for lesser items
    
def test_recursive_quick_sort_floats():
    assert quick_sort([2.2, 1.1, 0]) == [0, 1.1, 2.2]  # Hits line 24: list comprehension for lesser items with float comparison
    
def test_recursive_quick_sort_string():
    data = "quick_sort"
    assert "".join(quick_sort(list(data))) == "".join(sorted(data))  # Hits line 28: list comprehension and conversion back to string
    
def test_recursive_quick_sort_integers_pivot():
    unsorted = [3, 1, 4, 1, 5]
    assert quick_sort(unsorted) == [1, 1, 3, 4, 5]  # Hits line 32: base case check and pivot removal for integers with duplicates