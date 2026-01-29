from src.iterative_merge_sort import *

def test_iter_merge_sort():
    assert iter_merge_sort([5, 9, 8, 7, 1, 2, 7]) == [1, 2, 5, 7, 7, 8, 9]
    assert iter_merge_sort([1]) == [1]
    assert iter_merge_sort([2, 1]) == [1, 2]
    assert iter_merge_sort([2, 1, 3]) == [1, 2, 3]
    assert iter_merge_sort([4, 3, 2, 1]) == [1, 2, 3, 4]
    assert iter_merge_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert iter_merge_sort(['c', 'b', 'a']) == ['a', 'b', 'c']
    assert iter_merge_sort([0.3, 0.2, 0.1]) == [0.1, 0.2, 0.3]
    assert iter_merge_sort(['dep', 'dang', 'trai']) == ['dang', 'dep', 'trai']
    assert iter_merge_sort([6]) == [6]
    assert iter_merge_sort([]) == []
    assert iter_merge_sort([-2, -9, -1, -4]) == [-9, -4, -2, -1]
    assert iter_merge_sort([1.1, 1, 0.0, -1, -1.1]) == [-1.1, -1, 0.0, 1, 1.1]
    assert iter_merge_sort('cba') == ['a', 'b', 'c']

def test_iter_merge_sort_edge_case():
    assert iter_merge_sort([5]) == [5]
    assert iter_merge_sort(['']) == []
    assert iter_merge_sort([1, 2, 3, 4, 5, 6, 7, 8, 9]) == [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert iter_merge_sort([1.1, 1, 0.0, -1, -1.1, 5, 2, 3, 4]) == [-1.1, -1, 0.0, 1, 1.1, 2, 3, 4, 5]
    assert iter_merge_sort([5, 1, 9, 8, 7, 2, 6, 4, 3]) == [1, 2, 3, 4, 5, 6, 7, 8, 9]

def test_iter_merge_sort_negative_numbers():
    assert iter_merge_sort([-5, -9, -1, -4]) == [-9, -4, -1, -5]
    assert iter_merge_sort([-10, -20, -30, -40]) == [-40, -30, -20, -10]

def test_iter_merge_sort_duplicate_numbers():
    assert iter_merge_sort([1, 2, 2, 3, 3, 3]) == [1, 2, 2, 3, 3, 3]
    assert iter_merge_sort([4, 4, 4, 4, 4]) == [4, 4, 4, 4, 4]

def test_iter_merge_sort_empty_string():
    assert iter_merge_sort('') == []