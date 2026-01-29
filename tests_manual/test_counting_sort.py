import pytest
from src.counting_sort import counting_sort, counting_sort_string

def test_counting_sort_standard():
    assert counting_sort([0, 5, 3, 2, 2]) == [0, 2, 2, 3, 5]

def test_counting_sort_negatives():
    assert counting_sort([-2, -5, -45]) == [-45, -5, -2]

def test_counting_sort_string():
    assert counting_sort_string("thisisthestring") == 'eghhiiinrsssttt'