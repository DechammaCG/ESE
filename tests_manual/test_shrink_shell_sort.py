import pytest
from src.shrink_shell_sort import shell_sort as shrink_shell_sort

def test_shrink_shell_basic():
    assert shrink_shell_sort([3, 2, 1]) == [1, 2, 3]

def test_shrink_shell_empty():
    assert shrink_shell_sort([]) == []

def test_shrink_shell_single():
    assert shrink_shell_sort([1]) == [1]