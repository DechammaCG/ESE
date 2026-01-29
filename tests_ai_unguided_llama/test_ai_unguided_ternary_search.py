import pytest
from src.ternary_search import *

def test_lin_search():
    array = [1, 2, 3, 4, 5]
    target = 3
    assert lin_search(0, len(array)-1, array, target) == 2

def test_ite_ternary_search():
    array = [1, 2, 3, 4, 5]
    target = 3
    result = ite_ternary_search(array, target)
    assert result == 2

def test_rec_ternary_search():
    array = [1, 2, 3, 4, 5]
    target = 3
    result = rec_ternary_search(0, len(array)-1, array, target)
    assert result == 2

def test_incorrect_target():
    array = [1, 2, 3, 4, 5]
    target = 6
    result = ite_ternary_search(array, target)
    assert result == -1

def test_empty_array():
    array = []
    target = 3
    with pytest.raises(IndexError):
        ite_ternary_search(array, target)

def test_invalid_input():
    array = [1, 2, 3, 4, 5]
    target = "hello"
    result = ite_ternary_search(array, target)
    assert result == -1

def test_precision_edge_case():
    array = [1, 2, 3, 4, 5]
    target = 1
    precision = 1
    result = ite_ternary_search(array, target)
    assert result != -1