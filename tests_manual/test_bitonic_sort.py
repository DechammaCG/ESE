import pytest
from src.bitonic_sort import bitonic_sort

def test_bitonic_sort_ascending():
    arr = [12, 34, 92, -23, 0, -121, -167, 145]
    bitonic_sort(arr, 0, 8, 1)
    assert arr == [-167, -121, -23, 0, 12, 34, 92, 145]

def test_bitonic_sort_descending():
    arr = [12, 34, 92, -23, 0, -121, -167, 145]
    bitonic_sort(arr, 0, 8, 0)
    assert arr == [145, 92, 34, 12, 0, -23, -121, -167]