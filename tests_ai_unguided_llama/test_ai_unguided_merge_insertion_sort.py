import pytest
from src.merge_insertion_sort import *

def test_binary_search_insertion():
    assert binary_search_insertion([1, 2, 7, 9, 10], 4) == [1, 2, 4, 7, 9, 10]
    assert binary_search_insertion([1, 2, 3, 4, 5], 6) == [1, 2, 3, 4, 5, 6]
    assert binary_search_insertion([], 0) == []
    with pytest.raises(TypeError):
        binary_search_insertion("hello", 5)

def test_sortlist_2d():
    assert sortlist_2d([[9, 10], [1, 6], [7, 8], [2, 3], [4, 5]]) == [[1, 6], [2, 3], [4, 5], [7, 8], [9, 10]]
    assert sortlist_2d([]) == []
    with pytest.raises(TypeError):
        sortlist_2d("hello")

def test_merge_insertion_sort():
    assert merge_insertion_sort([0, 5, 3, 2, 2]) == [0, 2, 2, 3, 5]
    assert merge_insertion_sort([-2, -5, -45]) == [-45, -5, -2]
    assert merge_insertion_sort([]) == []
    assert merge_insertion_sort([1]) == [1]

def test_merge_insertion_sort_edge_cases():
    with pytest.raises(TypeError):
        merge_insertion_sort("hello")
    with pytest.raises(TypeError):
        merge_insertion_sort(123)
    assert merge_insertion_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert merge_insertion_sort([-1, -2, -3, -4, -5]) == [-5, -4, -3, -2, -1]

def test_merge_insertion_sort_permutations():
    import itertools
    permutations = list(itertools.permutations([0, 1, 2, 3, 4]))
    for p in permutations:
        assert merge_insertion_sort(p) == [0, 1, 2, 3, 4]