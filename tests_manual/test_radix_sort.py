import pytest
from src.radix_sort import radix_sort

def test_radix_basic():
    assert radix_sort([0, 5, 3, 2, 2]) == [0, 2, 2, 3, 5]

def test_radix_range():
    assert radix_sort(list(range(15))) == sorted(range(15))

def test_radix_reversed_range():
    assert radix_sort(list(range(14, -1, -1))) == sorted(range(15))

def test_radix_powers_of_ten():
    assert radix_sort([1, 100, 10, 1000]) == [1, 10, 100, 1000]