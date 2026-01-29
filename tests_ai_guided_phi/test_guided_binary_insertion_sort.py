import pytest
from src.binary_insertion_sort import binary_insertion_sort

def test_binary_insertion_standard():
    assert binary_insertion_sort([0, 4, 1234, 4, 1]) == [0, 1, 4, 4, 1234]

def test_binary_insertion_strings():
    lst = ['d', 'a', 'b', 'e', 'c']
    assert binary_insertion_sort(lst) == ['a', 'b', 'c', 'd', 'e']

def test_binary_insertion_empty():
    assert binary_insertion_sort([]) == []