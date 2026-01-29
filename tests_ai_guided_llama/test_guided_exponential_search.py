from src.exponential_search import *
import pytest


def test_exponential_search_bounds_1():
    collection = [1]
    target = 1
    assert exponential_search(collection, target) == 0


def test_exponential_search_bounds_2():
    collection = [1, 3, 9]
    target = 3
    assert exponential_search(collection, target) == 1


def test_exponential_search_bounds_3():
    collection = [1, 3, 9, 27, 81]
    target = 9
    assert exponential_search(collection, target) == 2


def test_exponential_search_bounds_4():
    collection = [1, 3, 9, 27, 81]
    target = 10
    assert exponential_search(collection, target) == -1


def test_exponential_search_bounds_5():
    collection = [1, 3, 9, 27, 81]
    target = 27
    assert exponential_search(collection, target) == 4


def test_exponential_search_bounds_6():
    collection = [1, 3, 9, 27, 81]
    target = 81
    assert exponential_search(collection, target) == 5


def test_exponential_search_bounds_7():
    collection = [1, 3, 9, 27, 81]
    target = 100
    assert exponential_search(collection, target) == -1


def test_exponential_search_bounds_8():
    collection = [1, 2, 4, 8, 16]
    target = 32
    assert exponential_search(collection, target) == -1


def test_exponential_search_bounds_9():
    collection = [1, 3, 9, 27, 81]
    target = 0
    assert exponential_search(collection, target) == -1


def test_exponential_search_bounds_10():
    collection = []
    target = 42
    assert exponential_search(collection, target) == -1