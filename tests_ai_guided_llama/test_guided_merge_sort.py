from src.merge_sort import *

def test_merge_sort_empty_collection():
    assert merge_sort([]) == []

def test_merge_sort_single_element_collection():
    assert merge_sort([1]) == [1]

def test_merge_sort_already_sorted_collection():
    assert merge_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

def test_merge_sort_reverse_sorted_collection():
    assert merge_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_merge_sort_unsorted_collection_with_duplicates():
    assert merge_sort([0, 5, 3, 2, 2]) == [0, 2, 2, 3, 5]

def test_merge_sort_negative_numbers():
    assert merge_sort([-2, -5, -45]) == [-45, -5, -2]

def test_merge_sort_collection_with_mixed_types():
    assert merge_sort([1, 'a', 2.0, False]) == [False, 1, 2.0, 'a']

def test_merge_sort_large_collection():
    large_collection = list(range(10000))
    assert merge_sort(large_collection) == sorted(large_collection)

def test_merge_sort_collection_with_duplicates_and_negatives():
    assert merge_sort([-2, -5, 5, 2, 2]) == [-5, -2, 2, 2, 5]

def test_merge_sort_collection_with_mixed_types_and_duplicates():
    mixed_collection = [1, 'a', 2.0, False, 'b', True]
    assert merge_sort(mixed_collection) == [False, 'a', 1, 2.0, True, 'b']

def test_merge_sort_collection_with_large_numbers():
    large_collection = [1000000] * 10000
    assert merge_sort(large_collection) == sorted(large_collection)

def test_merge_sort_collection_with_mixed_types_and_duplicates_and_negatives():
    mixed_collection = [-2, -5, 'a', 2.0, False, 'b', True]
    assert merge_sort(mixed_collection) == [False, 'a', -5, -2, 2.0, True, 'b']