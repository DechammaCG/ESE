import pytest
from src.pigeon_sort import *

def test_pigeon_sort_empty_array():
    assert pigeon_sort([]) == []

def test_pigeon_sort_single_element_array():
    assert pigeon_sort([1]) == [1]

def test_pigeon_sort_already_sorted_array():
    assert pigeon_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

def test_pigeon_sort_reverse_sorted_array():
    assert pigeon_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_pigeon_sort_duplicate_elements_array():
    assert pigeon_sort([1, 2, 2, 3, 3, 3]) == [1, 2, 2, 3, 3, 3]

def test_pigeon_sort_negative_numbers_array():
    with pytest.raises(ValueError):
        pigeon_sort([-5, -4, -3])

def test_pigeon_sort_non_integer_elements_array():
    with pytest.raises(TypeError):
        pigeon_sort([1, 2, 'a'])

def test_pigeon_sort_invalid_input_type():
    with pytest.raises(TypeError):
        pigeon_sort('123')


def test_pigeon_sort_user_input_validation():
    user_input = '123'
    with pytest.raises(TypeError):
        pigeon_sort(user_input)
    assert pigeon_sort([1, 2, 3]) == [1, 2, 3]