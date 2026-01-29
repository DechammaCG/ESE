from src.pancake_sort import *

def test_empt_arr():
    assert pancake_sort([]) == []

def test_one_element():
    assert pancake_sort([1]) == [1]

def test_two_elements():
    assert pancake_sort([5, 2]) == [2, 5]
    assert pancake_sort([2, 5]) == [2, 5]

def test_already_sorted():
    assert pancake_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

def test_reverse_sorted():
    assert pancake_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert pancake_sort([-5, -4, -3, -2, -1]) == [-5, -4, -3, -2, -1]

def test_duplicate_elements():
    assert pancake_sort([0, 5, 3, 2, 2]) == [0, 2, 2, 3, 5]
    assert pancake_sort([3, 3, 1, 2, 2]) == [1, 2, 2, 3, 3]

def test_empty_input():
    assert pancake_sort(None) is None

def test_input_type_error():
    with pytest.raises(TypeError):
        pancake_sort("abc")

def test_non_numeric_input():
    with pytest.raises(TypeError):
        pancake_sort([1, "a", 2])

def test_user_input_length_one():
    user_input = "1"
    assert pancake_sort(user_input) == [1]

def test_user_input_length_many():
    user_input = "1, 2, 3, 4, 5"
    assert pancake_sort(user_input) == [1, 2, 3, 4, 5]

def test_invalid_input_format():
    with pytest.raises(ValueError):
        input("Enter numbers separated by a comma:\n")