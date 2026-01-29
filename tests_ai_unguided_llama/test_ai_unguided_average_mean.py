import pytest
from src.average_mean import *

def test_mean_empty_list():
    with pytest.raises(ValueError):
        mean([])

def test_mean_single_element():
    assert mean([1]) == 1.0

def test_mean_multiple_elements():
    assert round(mean([1, 2, 3]), 1) == 2.0

def test_mean_negative_numbers():
    assert round(mean([-1, -2, -3]), 1) == -2.0

def test_mean_zero():
    with pytest.raises(ZeroDivisionError):
        mean([0])

def test_mean_non_numeric_input():
    with pytest.raises(TypeError):
        mean([1, 'a', 2])