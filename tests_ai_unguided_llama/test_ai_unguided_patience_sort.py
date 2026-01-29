from src.patience_sort import *
import pytest

@pytest.mark.parametrize("collection", [[1, 2, 3], [5, 4, 6], [7, 6, 5]])
def test_patience_sort_order(collection):
    assert patience_sort(collection) == collection

@pytest.mark.parametrize("collection", [[2, 1, 3], [4, 3, 2], [6, 5, 4]])
def test_patience_sort_reversed(collection):
    assert patience_sort(collection[::-1]) == sorted(collection)

def test_patience_sort_empty():
    with pytest.raises(RecursionError):
        patience_sort([])

@pytest.mark.parametrize("collection", [[1], [2, 3], [], [4, 5]])
def test_patience_sort_single_element(collection):
    assert patience_sort(collection) == collection

def test_patience_sort_duplicates():
    assert patience_sort([2, 1, 2, 1]) == [1, 1, 2, 2]

@pytest.mark.parametrize("collection", [[], [10, -9, 7]])
def test_patience_sort_edge_cases(collection):
    assert len(patience_sort(collection)) == len(set(collection))

def test_input_validation():
    with pytest.raises(TypeError):
        patience_sort("hello")

def test_merge_sort():
    unsorted = [5, 3, 8, 4]
    expected = sorted(unsorted)
    assert patience_sort(unsorted) == expected