import pytest
from src.cycle_sort import cycle_sort

def test_cycle_sort_integers():
    assert cycle_sort([4, 3, 2, 1]) == [1, 2, 3, 4]

def test_cycle_sort_floats():
    assert cycle_sort([-.1, -.2, 1.3, -.8]) == [-0.8, -0.2, -0.1, 1.3]

def test_cycle_sort_empty():
    assert cycle_sort([]) == []