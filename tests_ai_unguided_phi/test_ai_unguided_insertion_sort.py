
import pytest
from src.insertion_sort import insertion_sort
from typing import Any, List

T = TypeVar("T", bound=Comparable)

@pytest.fixture
def sorted_list():
    return [1, 2, 3, 4, 5]

@pytest.fixture
def reversed_list():
    return list(reversed([5, 4, 3, 2, 1]))

@pytest.mark.parametrize("collection", [sorted_list(), reversed_list()])
def test_insertion_sort(collection):
    sorted_copy = collection[:]
    result = insertion_sort(collection)
    
    assert list(result) == sorted_copy, "The list should be in ascending order."

@pytest.mark.parametrize("empty", [[], None])
def test_insertion_sort_with_none_or_empty(empty):
    if empty is not None:  # Insertionsort does nothing with none or an empty list, just returns it unchanged (which could also be tested as a built-in behavior)
        assert insertion_sort(empty) == [], "Insertion sort should return the same for no elements."

@pytest.mark.parametrize("single", [[1], [2], [-3]])
def test_insertion_sort_with_one_element(single):
    assert insertion_sort(single) == single, "Single element list should be returned as is"

@pytest.mark.parametrize("duplicate", [[1, 2], [5, 5]])
def test_insertion_sort_with_duplicates(duplicate):
    assert insertion_sort(duplicate) == sorted(duplicate), "Duplicates should be handled correctly"

@pytest.mark.parametrize("already_sorted", [[-5, -3, -1]])
def test_insertion_sort_with_descendingly_ordered(already_sorted):
    sorted_copy = already_sorted[:]
    assert list(insertion_sort(already_sorted)) == sorted_copy, "Already sorted in descending order should stay the same."
