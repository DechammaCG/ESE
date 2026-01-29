import pytest
from src.binary_insertion_sort import *

def test_binary_insertion_sort_empty_collection():
    assert binary_insertion_sort([]) == []

def test_binary_insertion_sort_single_element_collection():
    assert binary_insertion_sort([5]) == [5]

def test_binary_insertion_sort_sorted_collection():
    assert binary_insertion_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

def test_binary_insertion_sort_unsorted_collection():
    assert binary_insertion_sort([5, 2, 8, 3, 1]) == [1, 2, 3, 5, 8]

def test_binary_insertion_sort_duplicate_elements():
    assert binary_insertion_sort([5, 2, 2, 3, 1]) == [1, 2, 2, 3, 5]


def test_binary_insertion_sort_non_integer_values():
    with pytest.raises(TypeError):
        binary_insertion_sort(['a', 'b', 'c'])

def test_binary_insertion_sort_large_random_numbers():
    import random
    collection = [random.randint(-1000, 1000) for _ in range(100)]
    assert binary_insertion_sort(collection) == sorted(collection)

def test_binary_insertion_sort_large_random_letters_and_digits():
    import string
    import random
    collection = [random.choice(string.ascii_letters + string.digits) for _ in range(100)]
    assert binary_insertion_sort(collection) == sorted(collection)

