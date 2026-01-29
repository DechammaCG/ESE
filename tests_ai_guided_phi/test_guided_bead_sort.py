import pytest
from src.bead_sort import bead_sort

def test_bead_sort_integers():
    assert bead_sort([6, 11, 12, 4, 1, 5]) == [1, 4, 5, 6, 11, 12]

def test_bead_sort_with_zero():
    assert bead_sort([5, 0, 4, 3]) == [0, 3, 4, 5]

def test_bead_sort_type_error_floats():
    with pytest.raises(TypeError, match="Sequence must be list of non-negative integers"):
        bead_sort([1, 0.9, -1])

def test_bead_sort_type_error_string():
    with pytest.raises(TypeError):
        bead_sort("Hello")