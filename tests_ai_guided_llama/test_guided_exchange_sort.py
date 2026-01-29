from src.exchange_sort import *

import pytest

def test_exchange_sort_1():
    assert exchange_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_exchange_sort_16():
    numbers = [[1], [3, 4], [5]]
    expected_output = [[1], [3, 4], [5]]
    assert exchange_sort(numbers) == expected_output

def test_exchange_sort_17():
    numbers = [[2], [4, 5]]
    expected_output = [[2], [4, 5]]
    assert exchange_sort(numbers) == expected_output

def test_exchange_sort_18():
    numbers = [[1, 3], [4, 6]]
    expected_output = [[1, 3], [4, 6]]
    assert exchange_sort(numbers) == expected_output

def test_exchange_sort_19():
    numbers = [[5], [2, 7], [9]]
    expected_output = [[5], [2, 7], [9]]
    assert exchange_sort(numbers) == expected_output

def test_exchange_sort_20():
    numbers = [[1, 4, 6], [3, 5]]
    expected_output = [[1, 4, 6], [3, 5]]
    assert exchange_sort(numbers) == expected_output

def test_exchange_sort_21():
    numbers = [[2, 8], [11, 15]]
    expected_output = [[2, 8], [11, 15]]
    assert exchange_sort(numbers) == expected_output

def test_exchange_sort_24():
    numbers = [[1.5], [4.3], [0.8]]
    expected_output = [[0.8], [1.5], [4.3]]
    assert exchange_sort(numbers) == expected_output

def test_exchange_sort_25():
    numbers = [[10, 7], [9, 6]]
    expected_output = [[10, 7], [9, 6]]
    assert exchange_sort(numbers) == expected_output

def test_exchange_sort_26():
    numbers = [[1.2], [3.4], [5.6]]
    expected_output = [[1.2], [3.4], [5.6]]
    assert exchange_sort(numbers) == expected_output

def test_exchange_sort_27():
    numbers = [[8, 5], [3, 2]]
    expected_output = [[8, 5], [3, 2]]
    assert exchange_sort(numbers) == expected_output