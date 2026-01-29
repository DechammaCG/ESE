import pytest
from src.shell_sort import shell_sort

def test_shell_pure_standard():
    assert shell_sort([0, 5, 3, 2, 2]) == [0, 2, 2, 3, 5]

def test_shell_pure_empty():
    assert shell_sort([]) == []

def test_shell_pure_negative():
    assert shell_sort([-2, -5, -45]) == [-45, -5, -2]