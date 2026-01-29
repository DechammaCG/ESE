from src.odd_even_transposition_single_threaded import *

def test_odd_even_transposition_1():
    arr = [11, 22, 23, 24, 25]
    assert odd_even_transposition(arr) == [11, 22, 23, 24, 25]

def test_odd_even_transposition_2():
    arr = [22, 11, 23, 4, 25]
    assert odd_even_transposition(arr) == [11, 22, 23, 4, 25]

def test_odd_even_transposition_3():
    arr = [1, 5, 3, 2, 4]
    assert odd_even_transposition(arr) == [1, 2, 3, 4, 5]

def test_odd_even_transposition_4():
    arr = [13, 11, 18, 0, -1]
    assert odd_even_transposition(arr) == [-1, 0, 11, 13, 18]

def test_odd_even_transposition_5():
    arr = [3.1, .9, -2.8, 4.7, 1.1]
    assert odd_even_transposition(arr) == [-2.8, -0.9, 0.1, 1.1, 4.7]

def test_odd_even_transposition_6():
    arr = [11, 22, 23, 24, 25, 26]
    assert odd_even_transposition(arr) == [11, 12, 13, 14, 15, 16]

def test_odd_even_transposition_7():
    arr = [28, 29, 30, 31, 32]
    assert odd_even_transposition(arr) == [28, 29, 30, 31, 32]

def test_odd_even_transposition_8():
    arr = [2.1, .9, -0.8, 4.7, 1.1]
    assert odd_even_transposition(arr) == [-0.8, -0.1, 0.1, 1.1, 4.7]

def test_odd_even_transposition_9():
    arr = [1, 5, 3, 2, 4, 6]
    assert odd_even_transposition(arr) == [1, 2, 3, 4, 5, 6]

def test_odd_even_transposition_10():
    arr = [13, 11, 18, 0, -1, 24]
    assert odd_even_transposition(arr) == [-1, 0, 11, 13, 18, 24]