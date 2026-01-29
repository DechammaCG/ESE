import pytest
from src.pigeon_sort import pigeon_sort

def test_pigeon_standard():
    assert pigeon_sort([0, 5, 3, 2, 2]) == [0, 2, 2, 3, 5]

def test_pigeon_empty():
    assert pigeon_sort([]) == []

def test_pigeon_negative_range():
    assert pigeon_sort([-2, -5, -45]) == [-45, -5, -2]