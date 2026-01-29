import pytest
from src.insertion_sort import *

def test_insertion_sort():
    assert insertion_sort([0, 5, 3, 2, 2]) == [0, 2, 2, 3, 5]
    assert insertion_sort([]) == sorted([])
    assert insertion_sort([-2, -5, -45]) == sorted([-2, -5, -45])
    assert insertion_sort(['d', 'a', 'b', 'e', 'c']) == sorted(['d', 'a', 'b', 'e', 'c'])
    assert insertion_sort(random.sample(range(-50, 50), 100)) == sorted(random.sample(range(-50, 50), 100))
    assert insertion_sort(random.choices(string.ascii_letters + string.digits, k=100)) == sorted(random.choices(string.ascii_letters + string.digits, k=100))

def test_insertion_sort_edge_case():
    with pytest.raises(TypeError):
        insertion_sort("12345")

def test_insertion_sort_empty_collection():
    assert insertion_sort([]) == []

def test_insertion_sort_single_element_collection():
    assert insertion_sort([5]) == [5]

def test_insertion_sort_duplicate_elements():
    assert insertion_sort([2, 1, 3, 4, 1]) == [1, 1, 2, 3, 4]