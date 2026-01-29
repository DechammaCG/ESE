import pytest
from src.recursive_insertion_sort import *

def test_rec_insertion_sort():
    collection = [5, 2, 8, 1]
    n = len(collection)
    rec_insertion_sort(collection, n)
    assert collection == sorted(collection)

def test_empty_collection():
    collection = []
    rec_insertion_sort(collection, len(collection))
    assert collection == []

def test_single_element_collection():
    collection = [5]
    rec_insertion_sort(collection, len(collection))
    assert collection == [5]

def test_already_sorted_collection():
    collection = [1, 2, 3, 4, 5]
    n = len(collection)
    rec_insertion_sort(collection, n)
    assert collection == sorted(collection)

def test_unsorted_collection_with_duplicates():
    collection = [4, 2, 8, 6, 1]
    n = len(collection)
    rec_insertion_sort(collection, n)
    assert collection == sorted(collection)

def test_unsorted_collection_with_negative_numbers():
    collection = [-3, -2, -1]
    n = len(collection)
    rec_insertion_sort(collection, n)
    assert collection == sorted(collection)

def test_unsorted_collection_with_zero():
    collection = [0, 2, 4, 6]
    n = len(collection)
    rec_insertion_sort(collection, n)
    assert collection == sorted(collection)

def test_invalid_input_length():
    with pytest.raises(TypeError):
        rec_insertion_sort([1, 2, 3], "a")

def test_recursion_limit_exceeded():
    import sys
    original_recursion_limit = sys.getrecursionlimit()
    try:
        rec_insertion_sort([i for i in range(10000)], len([i for i in range(10000)]))
    except RecursionError:
        assert False, f"Recursion limit exceeded: {original_recursion_limit}"