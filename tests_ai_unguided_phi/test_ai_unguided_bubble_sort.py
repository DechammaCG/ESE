
import pytest
from src.bubble_sort import bubble_sort_iterative, bubble_sort_recursive
from typing import Any

@pytest.fixture
def empty_list():
    return []

@pytest.fixture
def list_of_zeros(n):
    return [0] * n

@pytest.fixture
def sorted_list():
    return sorted(sample(range(-50, 50), 100))

@pytest.mark.parametrize("collection", [empty_list(), list_of_zeros(2)])
def test_bubble_sort_iterative_handles_nulls(benchmark, collection):
    benchmark(bubble_sort_iterative, collection)

@pytest.mark.parametrize("collection", [empty_list(), list_of_zeros(2), []])
def test_bubble_sort_recursive_handles_nulls(benchmark, collection):
    benchmark(bubble_sort_recursive, collection)

@pytest.mark.parametrize("collection", [list_of_ones(), list_of_twos()])
def test_bubble_sort_iterative_handles_single_value_lists(benchmark, collection):
    benchmark(bubble_sort_iterative, collection)

@pytest.mark.parametrize("collection", [list_of_ones(), list_of_twos()])
def test_bubble_sort_recursive_handles_single_value_lists(benchmark, collection):
    benchmark(bubble_sort_recursive, collection)

@pytest.mark.parametrize("collection", [list_of_zeros(1), list_of_ones()])
def test_bubble_sort_iterative_handles_single_element_lists(benchmark, collection):
    benchmark(bubble_sort_iterative, collection)

@pytest.mark.parametrize("collection", [list_of_zeros(1), list_of_ones()])
def test_bubble_sort_recursive_handles_single_element_lists(benchmark, collection):
    benchmark(bubble_sort_recursive, collection)

@pytest.mark.parametrize("collection", [list_of_negatives(), list_of_positives()])
def test_bubble_sort_iterative_handles_mixed_lists(benchmark, collection):
    benchmark(bubble_sort_iterative, collection)

@pytest.mark.parametrize("collection", [list_of_negatives(), list_of_positives()])
def test_bubble_sort_recursive_handles_mixed_lists(benchmark, collection):
    benchmark(bubble031 

                Act as a professional QA engineer. Write an exhaustive pytest suite for the following Python code which includes tests that cover all branches and conditions with emphasis on edge cases:

