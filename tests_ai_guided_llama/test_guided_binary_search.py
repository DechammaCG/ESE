from src.binary_search import *
import bisect
import pytest

def test_bisect_left():
    assert bisect_left([0, 5, 7, 10, 15], 10) == 4
    assert bisect_left([0, 5, 7, 10, 15], 20) == -1

def test_bisect_right():
    assert bisect_right([0, 5, 7, 10, 15], 10) == 4
    assert bisect_right([0, 5, 7, 10, 15], 20) == -1

def test_insort_left():
    sorted_collection = [0, 5, 7, 10, 15]
    item = 12
    insort_left(sorted_collection, item)
    assert sorted_collection == [0, 5, 7, 10, 12, 15]

def test_insort_right():
    sorted_collection = [0, 5, 7, 10, 15]
    item = 12
    insort_right(sorted_collection, item)
    assert sorted_collection == [0, 5, 7, 10, 12, 15]

def test_binary_search():
    sorted_collection = [0, 5, 7, 10, 15]
    item = 10
    assert binary_search(sorted_collection, item) == 4

def test_binary_search_std_lib():
    sorted_collection = [0, 5, 7, 10, 15]
    item = 10
    assert binary_search_std_lib(sorted_collection, item) == 4

def test_binary_search_with_duplicates():
    sorted_collection = [0, 5, 5, 7, 10, 15, 15, 20, 20]
    item = 15
    assert binary_search_with_duplicates(sorted_collection, item) == [6]

def test_binary_search_by_recursion():
    sorted_collection = [0, 5, 7, 10, 15]
    item = 10
    assert binary_search_by_recursion(sorted_collection, item) == 4

def test_exponential_search():
    sorted_collection = [0, 5, 7, 10, 15]
    item = 10
    assert exponential_search(sorted_collection, item) == 4