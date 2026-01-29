import pytest
from src.odd_even_transposition_single_threaded import *

def test_odd_even_transposition_empty_list():
    assert odd_even_transposition([]) == []

def test_odd_even_transposition_single_element():
    arr = [5]
    assert odd_even_transposition(arr) == [5]

def test_odd_even_transposition_multiple_elements():
    arr = [5, 4, 3, 2, 1]
    assert odd_even_transposition(arr) == [1, 2, 3, 4, 5]

def test_odd_even_transposition_duplicate_elements():
    arr = [5, 4, 4, 2, 1]
    assert odd_even_transposition(arr) == [1, 2, 4, 4, 5]

def test_odd_even_transposition_negative_numbers():
    arr = [-5, -4, 3, 2, -1]
    assert odd_even_transposition(arr) == [-5, -1, 2, 3, -4]

def test_odd_even_transposition_floats():
    arr = [-.1, 1.1, .1, -2.9]
    assert odd_even_transposition(arr) == [-2.9, -0.1, 0.1, 1.1]

def test_odd_even_transposition_already_sorted():
    arr = [5, 4, 3, 2, 1]
    assert odd_even_transposition(arr) == [1, 2, 3, 4, 5]

def test_odd_even_transposition_reverse_sorted():
    arr = [10, 9, 8, 7, 6]
    assert odd_even_transposition(arr) == [6, 7, 8, 9, 10]

def test_odd_even_transposition_negative_numbers_and_duplicates():
    arr = [-5, -4, -3, -2, -1]
    assert odd_even_transposition(arr) == [-5, -1, -2, -3, -4]

def test_odd_even_transposition_large_list():
    import random
    arr = [random.randint(-100, 100) for _ in range(10)]
    sorted_arr = sorted(arr)
    assert all(x == y for x, y in zip(sorted_arr, odd_even_transposition(arr)))