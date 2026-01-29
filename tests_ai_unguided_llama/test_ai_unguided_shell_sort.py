import pytest
from src.shell_sort import *

def test_shell_sort_empty_collection():
    assert shell_sort([]) == []

def test_shell_sort_single_element_collection():
    assert shell_sort([1]) == [1]

def test_shell_sort_already_sorted_collection():
    assert shell_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

def test_shell_sort_reverse_sorted_collection():
    assert shell_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_shell_sort_collection_with_duplicates():
    assert shell_sort([1, 2, 2, 3, 3, 3]) == [1, 2, 2, 3, 3, 3]

def test_shell_sort_collection_with_negative_numbers():
    with pytest.raises(ValueError):
        shell_sort([-1, 0, 1])

def test_input_validation():
    with pytest.raises(TypeError):
        shell_sort("hello")

def test_gap_sequence():
    gaps = [701, 301, 132, 57, 23, 10, 4, 1]
    for i in range(len(gaps)):
        gap = gaps[i]
        assert gap > i

def test_insertion_point():
    collection = [5, 2, 8, 3, 1]
    expected_output = [1, 2, 3, 5, 8]
    shell_sort(collection)
    assert collection == expected_output