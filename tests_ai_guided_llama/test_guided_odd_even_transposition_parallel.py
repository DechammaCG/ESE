from src.odd_even_transposition_parallel import *

def test_odd_even_transposition():
    arr = list(range(10, 0, -1))
    result_arr = [13, 7, 5, 3, 1, 4, 2, 8, 9, 6]
    assert odd_even_transposition(arr) == result_arr

def test_odd_even_transposition_fail():
    arr = list(range(10, 0, -1))
    result_arr = [7, 5, 3, 1, 4, 2, 8, 9, 6, 13]
    assert odd_even_transposition(arr) == result_arr

def test_odd_even_transposition_empty():
    arr = []
    result_arr = []
    assert odd_even_transposition(arr) == result_arr

def test_odd_even_transposition_single_element():
    arr = [1]
    result_arr = [1]
    assert odd_even_transposition(arr) == result_arr

def test_odd_even_transposition_negative_numbers():
    arr = [-10, -5, 0, 2, 1, -7, -3, -9, -4, -8]
    result_arr = [-10, -8, -9, -7, -5, -4, 1, 0, 2, 3]
    assert odd_even_transposition(arr) == result_arr

def test_odd_even_transposition_floats():
    arr = [1.5, 2.8, 0.2, 4.1, 3.7, 5.9, 6.3, 7.5, 8.2, 9.1]
    result_arr = [1.5, 0.2, 2.8, 4.1, 3.7, 5.9, 6.3, 7.5, 8.2, 9.1]
    assert odd_even_transposition(arr) == result_arr