import pytest
from src.longest_increasing_subsequence import *

def test_longest_subsequence_empty():
    assert longest_subsequence([]) == []

def test_longest_subsequence_single_element():
    assert longest_subsequence([1]) == [1]

def test_longest_subsequence_one_element_multiple_times():
    assert longest_subsequence([2, 2, 2]) == [2, 2, 2]

def test_longest_subsequence_already_increasing():
    assert longest_subsequence([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

def test_longest_subsequence_not_increasing():
    assert longest_subsequence([5, 4, 3, 2, 1]) == []

def test_longest_subsequence_already_doubled():
    assert longest_subsequence([2, 4, 8, 16]) == [2, 4, 8, 16]

def test_longest_subsequence_mixed_increasing_decreasing():
    assert longest_subsequence([3, 2, 1, 4, 5]) == [3, 4, 5]

def test_longest_subsequence_already_sorted_multiple_times():
    assert longest_subsequence([1, 2, 3, 4, 5, 6]) == [1, 2, 3, 4, 5, 6]

def test_longest_subsequence_mixed_decreasing_increasing():
    assert longest_subsequence([6, 5, 4, 3, 2, 1]) == []

def test_longest_subsequence_single_element_repeated_multiple_times():
    assert longest_subsequence([10, 10, 10]) == [10, 10, 10]

def test_longest_subsequence_large_input():
    import random
    array = [random.randint(0, 100) for _ in range(20)]
    longest_subseq = longest_subsequence(array)
    assert len(longest_subseq) > 1

def test_longest_subsequence_unsorted_input():
    assert longest_subsequence([5, 2, 8, 1, 9]) == [1, 2, 5, 8, 9]