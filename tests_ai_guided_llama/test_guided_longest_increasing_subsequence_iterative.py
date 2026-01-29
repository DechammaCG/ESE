from src.longest_increasing_subsequence_iterative import *

def test_empty_array():
    assert longest_subsequence([]) == []

def test_single_element_array():
    assert longest_subsequence([1]) == [1]

def test_no_increasing_subsequence():
    assert longest_subsequence([5, 4, 3, 2, 1]) == [5]

def test_multiple_increasing_subsequences():
    assert longest_subsequence([10, 22, 9, 33, 21, 50, 41, 60, 80]) == [10, 22, 33, 50, 60, 80]

def test_no_valid_prev_for_last_element():
    assert longest_subsequence([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]