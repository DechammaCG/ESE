from src.pancake_sort import *

def test_specific_case_12():
    assert pancake_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_specific_case_24():
    assert pancake_sort([6, 3, 8, 10, 1]) == [1, 3, 6, 8, 10]

def test_specific_case_25():
    assert pancake_sort([6, 2, 1, 5, 4]) == [1, 2, 4, 5, 6]

def test_specific_case_27():
    assert pancake_sort([8, 7, 6, 3, 1]) == [1, 3, 6, 7, 8]

def test_specific_case_29():
    assert pancake_sort([9, 8, 7, 2, 1]) == [1, 2, 7, 8, 9]

def test_specific_case_31():
    assert pancake_sort([10, 2, 8, 6, 4]) == [2, 4, 6, 8, 10]

def test_specific_case_32():
    assert pancake_sort([1, 3, 2, 5, 4]) == [1, 2, 3, 4, 5]

def test_specific_case_33():
    assert pancake_sort([7, 6, 8, 2, 1]) == [1, 2, 6, 7, 8]

def test_specific_case_36():
    assert pancake_sort([11, 9, 3, 4, 5]) == [3, 4, 5, 9, 11]

def test_specific_case_37():
    assert pancake_sort([2, 6, 7, 8, 1]) == [1, 2, 6, 7, 8]

def test_specific_case_38():
    assert pancake_sort([4, 5, 3, 9, 2]) == [2, 3, 4, 5, 9]

def test_specific_case_39():
    assert pancake_sort([10, 6, 3, 8, 1]) == [1, 3, 6, 8, 10]