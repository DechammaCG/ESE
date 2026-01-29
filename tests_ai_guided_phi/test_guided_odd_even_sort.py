import pytest
from src.odd_even_sort import odd_even_sort

def test_odd_even_sort_standard():
    # >>> odd_even_sort([5 , 4 ,3 ,2 ,1])
    assert odd_even_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_odd_even_sort_empty():
    # >>> odd_even_sort([])
    assert odd_even_sort([]) == []

def test_odd_even_sort_negatives():
    # >>> odd_even_sort([-10 ,-1 ,10 ,2])
    assert odd_even_sort([-10, -1, 10, 2]) == [-10, -1, 2, 10]

def test_odd_even_sort_already_sorted():
    # >>> odd_even_sort([1 ,2 ,3 ,4])
    assert odd_even_sort([1, 2, 3, 4]) == [1, 2, 3, 4]