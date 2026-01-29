from src.linear_search import *

def test_linear_search_empty_sequence():
    assert linear_search([], 5) == -1

def test_linear_search_single_element_sequence():
    sequence = [3]
    target = 3
    assert linear_search(sequence, target) == 0

def test_linear_search_multiple_elements_sequence():
    sequence = [1, 2, 3, 4, 5]
    target = 3
    assert linear_search(sequence, target) == 2

def test_linear_search_sequence_with_duplicates():
    sequence = [2, 2, 2, 1, 3]
    target = 2
    assert linear_search(sequence, target) == 0

def test_rec_linear_search_empty_sequence():
    with pytest.raises(Exception):
        rec_linear_search([], 0, 0, 5)

def test_rec_linear_search_single_element_sequence():
    sequence = [3]
    low = 0
    high = len(sequence) - 1
    target = 3
    assert rec_linear_search(sequence, low, high, target) == 0

def test_rec_linear_search_multiple_elements_sequence():
    sequence = [1, 2, 3, 4, 5]
    low = 0
    high = len(sequence) - 1
    target = 3
    assert rec_linear_search(sequence, low, high, target) == 2

def test_rec_linear_search_sequence_with_duplicates():
    sequence = [2, 2, 2, 1, 3]
    low = 0
    high = len(sequence) - 1
    target = 2
    assert rec_linear_search(sequence, low, high, target) == 0

def test_rec_linear_search_invalid_bounds():
    sequence = [1, 2, 3, 4, 5]
    with pytest.raises(Exception):
        rec_linear_search(sequence, -1, 0, 3)

def test_rec_linear_search_invalid_bounds_empty_sequence():
    with pytest.raises(Exception):
        rec_linear_search([], 0, 0, 3)

def test_manual_test():
    user_input = "1,2,3,4,5"
    target = 3
    sequence = [int(item.strip()) for item in user_input.split(",")]
    result = linear_search(sequence, target)
    assert result == 2

if __name__ == "__main__":
    test_manual_test()