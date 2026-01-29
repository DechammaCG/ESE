import pytest
from src.intro_sort import sort as intro_sort

def test_intro_sort_standard():
    # >>> sort([4, 2, 6, 8, 1, 7, 8, 22, 14, 56, 27, 79, 23, 45, 14, 12])
    arr = [4, 2, 6, 8, 1, 7, 8, 22, 14, 56, 27, 79, 23, 45, 14, 12]
    expected = [1, 2, 4, 6, 7, 8, 8, 12, 14, 14, 22, 23, 27, 45, 56, 79]
    assert intro_sort(arr) == expected

def test_intro_sort_negatives():
    # >>> sort([-1, -5, -3, -13, -44])
    assert intro_sort([-1, -5, -3, -13, -44]) == [-44, -13, -5, -3, -1]

def test_intro_sort_empty():
    # >>> sort([])
    assert intro_sort([]) == []

def test_intro_sort_floats():
    # >>> sort([1.7, 1.0, 3.3, 2.1, 0.3 ])
    assert intro_sort([1.7, 1.0, 3.3, 2.1, 0.3]) == [0.3, 1.0, 1.7, 2.1, 3.3]

def test_intro_sort_strings():
    # >>> sort(['d', 'a', 'b', 'e', 'c'])
    assert intro_sort(['d', 'a', 'b', 'e', 'c']) == ['a', 'b', 'c', 'd', 'e']