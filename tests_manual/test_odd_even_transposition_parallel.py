import pytest
from src.odd_even_transposition_parallel import odd_even_transposition

def test_parallel_range():
    # >>> odd_even_transposition(list(range(10)[::-1])) == sorted(list(range(10)[::-1]))
    assert odd_even_transposition(list(range(10)[::-1])) == sorted(list(range(10)[::-1]))

def test_parallel_strings():
    # >>> odd_even_transposition(["a", "x", "c"]) == sorted(["x", "a", "c"])
    # Note: The doctest says sorted(["x", "a", "c"]), which results in ["a", "c", "x"]
    assert odd_even_transposition(["a", "x", "c"]) == ["a", "c", "x"]

def test_parallel_floats():
    # >>> odd_even_transposition([1.9, 42.0, 2.8]) == sorted([1.9, 42.0, 2.8])
    assert odd_even_transposition([1.9, 42.0, 2.8]) == [1.9, 2.8, 42.0]

def test_parallel_booleans():
    # >>> odd_even_transposition([False, True, False]) == sorted([False, False, True])
    assert odd_even_transposition([False, True, False]) == [False, False, True]

def test_parallel_negative_ints():
    # >>> unsorted_list = [-442, -98, -554, 266, -491, 985, -53, -529, 82, -429]
    unsorted = [-442, -98, -554, 266, -491, 985, -53, -529, 82, -429]
    assert odd_even_transposition(unsorted) == sorted(unsorted)