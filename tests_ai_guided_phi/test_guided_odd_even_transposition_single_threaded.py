import pytest
from src.odd_even_transposition_single_threaded import odd_even_transposition

def test_transposition_single_reverse():
    # >>> odd_even_transposition([5, 4, 3, 2, 1])
    assert odd_even_transposition([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_transposition_single_mixed():
    # >>> odd_even_transposition([13, 11, 18, 0, -1])
    assert odd_even_transposition([13, 11, 18, 0, -1]) == [-1, 0, 11, 13, 18]

def test_transposition_single_floats():
    # >>> odd_even_transposition([-.1, 1.1, .1, -2.9])
    assert odd_even_transposition([-.1, 1.1, .1, -2.9]) == [-2.9, -0.1, 0.1, 1.1]