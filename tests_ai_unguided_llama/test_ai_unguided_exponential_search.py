import pytest
from src.exponential_search import *

def test_binary_search_by_recursion():
    assert binary_search_by_recursion([1, 2, 3, 4, 5], 3) == 2
    assert binary_search_by_recursion([1, 2, 3, 4, 5], 6) == -1
    assert binary_search_by_recursion([], 3) == -1
    with pytest.raises(ValueError):
        binary_search_by_recursion([1, 2, 3, 4, 5], [1, 2, 3, 4, 5])

def test_exponential_search():
    assert exponential_search([1, 2, 3, 4, 5], 3) == 2
    assert exponential_search([1, 2, 3, 4, 5], 6) == -1
    assert exponential_search([], 3) == -1
    with pytest.raises(ValueError):
        exponential_search([1, 2, 3, 4, 5], [1, 2, 3, 4, 5])

def test_exponential_search_empty_collection():
    assert exponential_search([], 3) == -1

def test_exponential_search_single_element_collection():
    assert exponential_search([1], 1) == 0
    assert exponential_search([1], 2) == -1

def test_exponential_search_zero_bound():
    assert exponential_search([1, 2, 3, 4, 5], 6) == -1

def test_exponential_search_large_collection():
    collection = [i for i in range(1000)]
    target = 500
    assert exponential_search(collection, target) == 499