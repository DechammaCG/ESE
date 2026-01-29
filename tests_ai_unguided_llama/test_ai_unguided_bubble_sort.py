import pytest
import timeit
from src.bubble_sort import *
import random
import string

@pytest.mark.parametrize("collection", [[0, 5, 2, 3, 2], [], [-2, -45, -5], [-23, 0, 6, -4, 34]])
def test_bubble_sort_iterative(collection):
    assert bubble_sort_iterative(collection) == sorted(collection)

@pytest.mark.parametrize("collection", [[0, 5, 2, 3, 2], [], [-2, -45, -5], [-23, 0, 6, -4, 34]])
def test_bubble_sort_recursive(collection):
    assert bubble_sort_recursive(collection) == sorted(collection)

@pytest.mark.parametrize("collection", [['d', 'a', 'b', 'e'], ['z', 'a', 'y', 'b', 'x', 'c'], [1.1, 3.3, 5.5, 7.7, 2.2, 4.4, 6.6], [1, 3.3, 5, 7.7, 2, 4.4, 6]])
def test_bubble_sort_iterative_mixed_types(collection):
    assert bubble_sort_iterative(collection) == sorted(collection)

@pytest.mark.parametrize("collection", [['d', 'a', 'b', 'e'], ['z', 'a', 'y', 'b', 'x', 'c'], [1.1, 3.3, 5.5, 7.7, 2.2, 4.4, 6.6], [1, 3.3, 5, 7.7, 2, 4.4, 6]])
def test_bubble_sort_recursive_mixed_types(collection):
    assert bubble_sort_recursive(collection) == sorted(collection)

@pytest.mark.parametrize("collection", [range(-50, 50), random.choices(string.ascii_letters + string.digits, k=100)])
def test_bubble_sort_iterative_random_collection(collection):
    assert bubble_sort_iterative(collection) == sorted(collection)

@pytest.mark.parametrize("collection", [range(-50, 50), random.choices(string.ascii_letters + string.digits, k=100)])
def test_bubble_sort_recursive_random_collection(collection):
    assert bubble_sort_recursive(collection) == sorted(collection)

def test_benchmark():


    num_runs = 10_000
    unsorted = random.sample(range(-50, 50), 100)
    timer_iterative = timeit(
        "bubble_sort_iterative(unsorted[:])", globals=globals(), number=num_runs
    )
    print("\nIterative bubble sort:")
    print(*bubble_sort_iterative(unsorted), sep=",")
    print(f"Processing time (iterative): {timer_iterative:.5f}s for {num_runs:,} runs")

    unsorted = random.sample(range(-50, 50), 100)
    timer_recursive = timeit(
        "bubble_sort_recursive(unsorted[:])", globals=globals(), number=num_runs
    )
    print("\nRecursive bubble sort:")
    print(*bubble_sort_recursive(unsorted), sep=",")
    print(f"Processing time (recursive): {timer_recursive:.5f}s for {num_runs:,} runs")