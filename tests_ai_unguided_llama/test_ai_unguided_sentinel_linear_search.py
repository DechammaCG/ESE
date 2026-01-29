import pytest
from src.sentinel_linear_search import *

def test_sentinel_linear_search_found():
    sequence = [1, 2, 3]
    target = 2
    assert sentinel_linear_search(sequence, target) == 1

def test_sentinel_linear_search_not_found():
    sequence = [1, 2, 3]
    target = 4
    assert sentinel_linear_search(sequence, target) is None

def test_sentinel_linear_search_empty_sequence():
    sequence = []
    target = 2
    assert sentinel_linear_search(sequence, target) is None

def test_sentinel_linear_search_sequence_with_duplicates():
    sequence = [1, 2, 3, 2]
    target = 2
    assert sentinel_linear_search(sequence, target) == 1

def test_sentinel_linear_search_sequence_with_negative_numbers():
    sequence = [-1, -2, 3]
    target = -2
    assert sentinel_linear_search(sequence, target) == 1

def test_sentinel_linear_search_sequence_with_zero():
    sequence = [0, 1, 2]
    target = 0
    assert sentinel_linear_search(sequence, target) == 0

def test_input_validation_empty_sequence():
    with pytest.raises(TypeError):
        sentinel_linear_search("", 5)

def test_input_validation_non_list_sequence():
    with pytest.raises(TypeError):
        sentinel_linear_search(12345, 1)

def test_input_validation_target_not_integer():
    sequence = [1, 2, 3]
    target = "a"
    assert sentinel_linear_search(sequence, target) is None

def test_sentinel_linear_search_user_input_validation():
    user_input = ""
    with pytest.raises(ValueError):
        sentinel_linear_search(user_input, 5)

def test_sentinel_linear_search_sequence_length_validation():
    sequence = [1, 2]
    target = 3
    assert sentinel_linear_search(sequence, target) is None

def test_input_validation_target_out_of_range():
    sequence = [1, 2, 3]
    target = 1000000
    with pytest.raises(ValueError):
        sentinel_linear_search(sequence, target)

def test_sentinel_linear_search_sequence_is_modified():
    sequence = [1, 2, 3]
    target = 2
    result = sentinel_linear_search(sequence, target)
    assert sequence == [1, 2, 3]

def test_sentinel_linear_search_user_input_validation_empty_target():
    user_input = ""
    with pytest.raises(ValueError):
        sentinel_linear_search(user_input, "")