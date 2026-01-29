import pytest
from src.bucket_sort import bucket_sort

def test_bucket_sort_mixed():
    data = [-1, 2, -5, 0]
    assert bucket_sort(data) == sorted(data)

def test_bucket_sort_floats():
    data = [5.5, 2.2, -1.1, 3.3, 0.0]
    assert bucket_sort(data) == sorted(data)

def test_bucket_sort_single_element():
    assert bucket_sort([1]) == [1]

def test_bucket_sort_duplicates():
    data = [1, 2, 2, 1, 1, 3]
    assert bucket_sort(data) == sorted(data)