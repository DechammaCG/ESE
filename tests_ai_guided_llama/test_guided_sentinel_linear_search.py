from src.sentinel_linear_search import *

def test_target_not_in_list():
    assert sentinel_linear_search([1,2,3], 4) == None

def test_target_found_at_position_0():
    sequence = [10,20,30]
    target = 20
    result = sentinel_linear_search(sequence, target)
    assert result == 1

def test_target_found_at_position_last():
    sequence = [1,2,3]
    target = 1
    result = sentinel_linear_search(sequence, target)
    assert result == 0

def test_target_found_between_positions():
    sequence = [10,20,30,40]
    target = 20
    result = sentinel_linear_search(sequence, target)
    assert result == 1

def test_target_not_in_sequence_after_sentinel_pop():
    sequence = [1,2,3]
    sequence.append(4)
    target = 5
    result = sentinel_linear_search(sequence, target)
    assert result is None

def test_empty_list():
    sequence = []
    target = 10
    result = sentinel_linear_search(sequence, target)
    assert result is None

def test_sequence_with_single_element_sentinel_pop():
    sequence = [1]
    sequence.append(2)
    target = 2
    result = sentinel_linear_search(sequence, target)
    assert result == 0

def test_sequence_with_multiple_elements_sentinel_pop():
    sequence = [10,20,30]
    sequence.append(40)
    target = 30
    result = sentinel_linear_search(sequence, target)
    assert result == 1