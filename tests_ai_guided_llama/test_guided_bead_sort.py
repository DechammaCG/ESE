from src.bead_sort import *

def test_bead_sort_sequence():
    assert bead_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_bead_sort_empty_sequence():
    assert bead_sort([]) == []

def test_bead_sort_single_element():
    assert bead_sort([5]) == [5]

def test_bead_sort_duplicate_elements():
    assert bead_sort([5, 4, 4, 3, 2, 1]) == [1, 2, 3, 4, 4, 5]

def test_bead_sort_negative_numbers():
    with pytest.raises(TypeError):
        bead_sort([5, -4, 4, 3, 2])

def test_bead_sort_non_integer_elements():
    with pytest.raises(TypeError):
        bead_sort([5.0, 4, 4, 3, 2])