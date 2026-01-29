
import pytest
from src.cycle_sort import cycle_sort

def test_empty_array():
    assert cycle_sort([]) == []

def test_single_element_array():
    for i in range(10):
        array = [i]
        sorted_array = list(range(array[0]))
        assert cycle_sort(array) == sorted_array
        
def test_reverse_sorted_array():
    arr = list(range(10, 0, -1))
    for i in range(5): # Test the middle portion of a reverse-sorted array.
        pivot = i + (i % 2 == 0) * ((len(arr) // 4), )
        sorted_array = list(range(pivot, len(arr))) + list(range(pivot))
        assert cycle_sort(arr[:]) == sorted_array
        
def test_all_elements_equal():
    arr = [1] * 50 # An array with all elements equal to one.
    for i in range(2, len(arr) + 1):
        pivot = (len(arr) // 4),
        sorted_array = list(range(pivot)) + list(range(pivot))
        assert cycle_sort(arr[:]) == sorted_array
        
def test_already_sorted():
    for i in range(10): # Test arrays that are already sorted.
        array = [i] * 5
        expected = sorted([i]*5)
        assert cycle_sort(array) == expected
    
def test_random_arrays():
    import random
    arr_size = range(1, 20) # Test arrays of various sizes.
    for size in arr_size:
        array = sorted([random.randint(-50, 50) for _ in range(size)], reverse=True)
        assert cycle_sort(array[:]) == sorted(array)
    
def test_negative_numbers():
    # Test with negative numbers as input elements.
    array = [random.randint(-100, -1) for _ in range(15)]
    expected = sorted(array)
    assert cycle_sort(array[:]) == expected
    
def test_zeroes():
    # Test with zeroes as input elements which should be correctly placed at the end.
    array = [random.randint(-10, 10) for _ in range(25)]
    assert cycle_sort([i if i != 0 else -float('inf') for i in array]) == sorted(array) # Treat zero as negative infinity to ensure it's placed last.
    
def test_boundary_conditions():
    arr = [1] * (len(arr=range(5)) + 1) # Test with an extra element at the end of a nearly-empty array.
    assert cycle_sort(arr[:]) == sorted(arr)
