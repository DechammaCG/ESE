import pytest
from src.double_linear_search_recursion import *

def test_search_left_empty():
    assert search([], 5) == -1

def test_search_right_empty():
    assert search([3,2,1], 4) == -1

def test_search_left_equals_key():
    assert search([1, 2, 3, 4, 5], 3) == 2

def test_search_right_equals_key():
    assert search([1, 2, 3, 4, 5], 5) == 4

def test_search_left_not_equals_key():
    assert search([1, 2, 3, 4, 5], 6) == -1

def test_search_right_not_equals_key():
    assert search([1, 2, 3, 4, 5], 1) == 0

def test_search_left_greater_than_right():
    with pytest.raises(RecursionError):
        search([1, 2, 3, 4, 5], 6)

def test_search_right_less_than_left():
    assert search([1, 2, 3, 4, 5], 0) == -1