import pytest
from src.slowsort import *

def test_slowsort_start_none():
    sequence = [4, 2, 5, 1]
    slowsort(sequence)
    assert sequence == [1, 2, 4, 5]

def test_slowsort_end_none():
    sequence = [4, 2, 5, 1]
    slowsort(sequence, None, None)
    assert sequence == [1, 2, 4, 5]

def test_slowsort_both_none():
    sequence = [4, 2, 5, 1]
    slowsort(sequence, None, None)
    assert sequence == [1, 2, 4, 5]

def test_slowsort_invalid_start():
    with pytest.raises(TypeError):
        slowsort([1, 2, 3], 10)

def test_slowsort_invalid_end():
    with pytest.raises(TypeError):
        slowsort([1, 2, 3], None, 10)

def test_slowsort_empty_sequence():
    sequence = []
    slowsort(sequence)
    assert len(sequence) == 0

def test_slowsort_single_element_sequence():
    sequence = [5]
    slowsort(sequence)
    assert sequence == [5]

def test_slowsort_already_sorted_in_place():
    sequence = [1, 2, 3, 4, 5]
    slowsort(sequence, None, None)
    assert sequence == [1, 2, 3, 4, 5]

def test_slowsort_reverse_sorted_in_place():
    sequence = [5, 4, 3, 2, 1]
    slowsort(sequence, None, None)
    assert sequence == [1, 2, 3, 4, 5]

def test_slowsort_duplicate_elements():
    sequence = [1, 2, 2, 3, 3, 3]
    slowsort(sequence, None, None)
    assert sequence == [1, 2, 2, 3, 3, 3]