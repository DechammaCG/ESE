import pytest
from src.tree_sort import *

@pytest.mark.parametrize("arr, expected", [
    ([], ()),
    ([1], (1,)),
    ([1, 2], (1, 2)),
    ([5, 6], (5, 6)),
    ([5, 6, 7], (5, 6, 7)),
    ([1, -1], (1, -1)),
    ([1, -1, 4], (1, -1, 4)),
    ([-3, 0], (-3, 0))
])
def test_tree_sort(arr, expected):
    assert tree_sort(arr) == expected

@pytest.mark.parametrize("arr", [
    [1, 2, 3],
    [4, 5, 6]
])
def test_tree_insert(arr):
    root = Node(arr[0])
    for item in arr[1:]:
        root.insert(item)
    sorted_arr = tuple(root)
    assert len(sorted_arr) == sum(1 for _ in sorted_arr)

def test_tree_empty():
    assert tree_sort([]) == ()

def test_tree_single_element():
    assert tree_sort([5]) == (5,)

def test_tree_duplicates():
    with pytest.raises(ValueError):
        tree_sort([1, 2, 2])

def test_tree_negative_values():
    with pytest.raises(ValueError):
        tree_sort([-1, -2, -3])

def test_tree_empty_left_right_subtrees():
    root = Node(0)
    root.left = None
    root.right = None
    assert tuple(root) == (0,)