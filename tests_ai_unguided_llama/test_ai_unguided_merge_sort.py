from src.merge_sort import *

def test_merge_sort_empty_collection():
    assert merge_sort([]) == []

def test_merge_sort_single_element():
    assert merge_sort([1]) == [1]

def test_merge_sort_already_sorted():
    assert merge_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

def test_merge_sort_reverse_sorted():
    assert merge_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_merge_sort_duplicate_elements():
    assert merge_sort([0, 5, 3, 2, 2]) == [0, 2, 2, 3, 5]

def test_merge_sort_negative_numbers():
    assert merge_sort([-2, -5, -45]) == [-45, -5, -2]

def test_merge_sort_mixed_types_input():
    import pytest
    with pytest.raises(TypeError):
        merge_sort([1, 'a', None])

def test_merge_sort_invalid_user_input():
    user_input = "hello"
    try:
        merge_sort(user_input)
        assert False
    except ValueError:
        pass

def test_merge_sort_valid_user_input():
    user_input = "2,4,6,8,10"
    sorted_list = merge_sort(user_input)
    assert sorted_list == [2, 4, 6, 8, 10]

def test_merge_sort_large_collection():
    import time
    start_time = time.time()
    collection = [i for i in range(1000)]
    sorted_list = merge_sort(collection)
    end_time = time.time()
    assert len(sorted_list) == len(collection)
    assert end_time - start_time < 1