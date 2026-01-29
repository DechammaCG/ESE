import pytest
from src.tree_sort import tree_sort

def test_tree_empty():
    assert tree_sort([]) == ()

def test_tree_single():
    assert tree_sort((1,)) == (1,)

def test_tree_two_elements():
    assert tree_sort((1, 2)) == (1, 2)

def test_tree_list_input():
    assert tree_sort([5, 2, 7]) == (2, 5, 7)

def test_tree_mixed_negatives():
    assert tree_sort((5, -4, 9, 2, 7)) == (-4, 2, 5, 7, 9)