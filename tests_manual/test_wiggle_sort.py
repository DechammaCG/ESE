import pytest
from src.wiggle_sort import wiggle_sort

def test_wiggle_standard():
    assert wiggle_sort([0, 5, 3, 2, 2]) == [0, 5, 2, 3, 2]

def test_wiggle_empty():
    assert wiggle_sort([]) == []

def test_wiggle_negative_integers():
    assert wiggle_sort([-2, -5, -45]) == [-45, -2, -5]

def test_wiggle_floats():
    assert wiggle_sort([-2.1, -5.68, -45.11]) == [-45.11, -2.1, -5.68]