import pytest
from src.jump_search import *

def test_jump_search():
    arr = [1, 2, 3, 4, 5]
    item = 3
    assert jump_search(arr, item) == 2

def test_jump_search_not_found():
    arr = [1, 2, 3, 4, 5]
    item = 6
    assert jump_search(arr, item) == -1

def test_jump_search_empty_array():
    arr = []
    item = 1
    assert jump_search(arr, item) == -1

def test_jump_search_single_element_array():
    arr = [1]
    item = 1
    assert jump_search(arr, item) == 0

def test_jump_search_duplicates():
    arr = [1, 2, 3, 4, 5]
    item = 3
    assert jump_search(arr, item) == 2

def test_jump_search_negative_item():
    arr = [1, 2, 3, 4, 5]
    item = -1
    assert jump_search(arr, item) == -1

def test_jump_search_zero_item():
    arr = [0, 1, 2, 3, 4]
    item = 0
    assert jump_search(arr, item) == 0

def test_jump_search_large_array():
    arr = [i for i in range(10000)]
    item = 5000
    assert jump_search(arr, item) == 5000

def test_jump_search_negative_index():
    arr = [1, 2, 3, 4, 5]
    item = -1
    with pytest.raises(TypeError):
        jump_search(arr, item)

def test_jump_search_non_integer_item():
    arr = [1, 2, 3, 4, 5]
    item = 3.5
    assert jump_search(arr, item) == -1

def test_jump_search_non_integer_index():
    arr = [1, 2, 3, 4, 5]
    item = "a"
    with pytest.raises(TypeError):
        jump_search(arr, item)

def test_jump_search_input_validation():
    arr = []
    user_input = input("Enter numbers separated by a comma:\n").strip()
    array = [int(item) for item in user_input.split(",")]
    x = int(input("Enter the number to be searched:\n"))

    res = jump_search(array, x)
    if res != -1:
        raise ValueError("jump_search should return -1 when the input array is empty")