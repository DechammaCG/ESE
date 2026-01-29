from src.bubble_sort import bubble_sort_iterative, bubble_sort_recursive
import pytest
import random
import string

def test_1():
    assert bubble_sort_iterative([0, 5, 2, 3, 2]) == [0, 2, 2, 3, 5]

def test_4():
    assert len(bubble_sort_iterative([])) == 0

def test_45():
    assert bubble_sort_iterative([-2, -45, -5]) == [-45, -5, -2]

def test_46():
    assert bubble_sort_recursive([-23, 0, 6, -4, 34]) == [-23, -4, 0, 6, 34]

def test_47():
    assert bubble_sort_iterative([0, 5, 2, 3, 2]) == [0, 2, 2, 3, 5]
    assert bubble_sort_recursive([0, 5, 2, 3, 2]) == [0, 2, 2, 3, 5]

def test_48():
    assert len(bubble_sort_iterative([])) == 0
    assert bubble_sort_recursive([]) == []

def test_49():
    assert bubble_sort_recursive([-23, 0, 6, -4, 34]) == [-23, -4, 0, 6, 34]
    assert bubble_sort_iterative([-23, 0, 6, -4, 34]) == [-23, -4, 0, 6, 34]

def test_50():
    assert bubble_sort_recursive(['d', 'a', 'b', 'e']) == ['a', 'b', 'c', 'd', 'e']
    assert bubble_sort_iterative(['d', 'a', 'b', 'e']) == ['a', 'b', 'c', 'd', 'e']

def test_51():
    assert bubble_sort_recursive(['z', 'a', 'y', 'b', 'x', 'c']) == ['a', 'b', 'c', 'x', 'y', 'z']
    assert bubble_sort_iterative(['z', 'a', 'y', 'b', 'x', 'c']) == ['a', 'b', 'c', 'x', 'y', 'z']

def test_52():
    assert bubble_sort_recursive([1.1, 3.3, 5.5, 7.7, 2.2, 4.4, 6.6]) == [1.1, 2.2, 3.3, 4.4, 5.5, 6.6, 7.7]
    assert bubble_sort_iterative([1.1, 3.3, 5.5, 7.7, 2.2, 4.4, 6.6]) == [1.1, 2.2, 3.3, 4.4, 5.5, 6.6, 7.7]

def test_53():
    assert bubble_sort_recursive([1, 3.3, 5, 7.7, 2, 4.4, 6]) == [1, 2, 3.3, 4.4, 5, 6, 7.7]
    assert bubble_sort_iterative([1, 3.3, 5, 7.7, 2, 4.4, 6]) == [1, 2, 3.3, 4.4, 5, 6, 7.7]

def test_54():
    assert bubble_sort_recursive(random.sample(range(-50, 50), 100)) == sorted(random.sample(range(-50, 50), 100))
    assert bubble_sort_iterative(random.sample(range(-50, 50), 100)) == sorted(random.sample(range(-50, 50), 100))

def test_57():
    assert bubble_sort_recursive(random.choices(string.ascii_letters + string.digits, k=100)) == sorted(random.choices(string.ascii_letters + string.digits, k=100))
    assert bubble_sort_iterative(random.choices(string.ascii_letters + string.digits, k=100)) == sorted(random.choices(string.ascii_letters + string.digits, k=100))

def test_99():
    unsorted = random.sample(range(-50, 50), 100)
    timer_recursive = timeit(
        "bubble_sort_recursive(unsorted[:])", globals=globals(), number=10_000
    )
    print("\nRecursive bubble sort:")
    print(*bubble_sort_recursive(unsorted[:]), sep=",")
    print(f"Processing time (recursive): {timer_recursive:.5f}s")

def test_100():
    unsorted = random.sample(range(-50, 50), 100)
    timer_iterative = timeit(
        "bubble_sort_iterative(unsorted[:])", globals=globals(), number=10_000
    )
    print("\nIterative bubble sort:")
    print(*bubble_sort_iterative(unsorted[:]), sep=",")
    print(f"Processing time (iterative): {timer_iterative:.5f}s")