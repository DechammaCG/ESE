from src.bucket_sort import *
import pytest


def test_bucket_sort():
    assert bucket_sort([4, 5, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert bucket_sort([0, 1, -10, 15, 2, -2]) == [-10, -2, 0, 1, 2, 15]
    assert bucket_sort([1.1, 1.2, -1.2, 0, 2.4]) == [-1.2, 0, 1.1, 1.2, 2.4]
    assert bucket_sort([5, 5, 5, 5, 5]) == [5, 5, 5, 5, 5]
    assert bucket_sort([-5, -1, -6, -2]) == [-6, -5, -2, -1]


def test_bucket_sort_empty_list():
    assert bucket_sort([]) == []


def test_bucket_sort_single_element_list():
    assert bucket_sort([1]) == [1]


def test_bucket_sort_duplicate_elements():
    assert bucket_sort([5, 5, 5, 5, 5]) == [5, 5, 5, 5, 5]


def test_bucket_sort_negative_numbers():
    assert bucket_sort([-5, -1, -6, -2]) == [-6, -5, -2, -1]


def test_bucket_sort_floats():
    assert bucket_sort([1.1, 1.2, -1.2, 0, 2.4]) == [-1.2, 0, 1.1, 1.2, 2.4]


def test_bucket_sort_large_numbers():
    assert bucket_sort([-1e10, 1e10]) == [-1e10, 1e10]


def test_bucket_sort_random_numbers():
    import random
    collection = random.sample(range(-50, 50), 50)
    assert bucket_sort(collection) == sorted(collection)