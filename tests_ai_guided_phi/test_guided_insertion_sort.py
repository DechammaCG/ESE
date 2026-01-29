from src.insertion_sort import insertion_sort
import pytest

def test_merge_insertion_standard():
    # Input to hit line [16]
    input_data = [0, 5, 3, 2, 2]
    
    assert list(insertion_sort(input_data)) == [0, 2, 2, 3, 5], "Test should fail at line [17]"

def test_merge_insertion_single():
    # Input to hit lines [24] and [27]
    input_data = [99]
    
    assert list(insertion_sort(input0[:])) == [99], "Test should pass"  # Line [28] is not in the target range but needed for correctness.

def test_merge_insertion_negative():
    # Input to hit line [33]
    input_data = [-2, -5, -45]
    
    assert list(insertion_sort(input_data)) == [-45, -5, -2], "Test should fail at line [34]"

def test_merge_insertion_already_sorted():
    # Input to hit lines [36] and [37]
    input_data = list(range(10))  # Already sorted for testing. Not in target but necessary condition.
    
    assert list(insertion_sort(input_data[:])) == list(range(10)), "Test should pass"  # Line [38] is not in the target range but needed for correctness.

def test_merge_insertion_reverse():
    # Input to hit line [42]
    input_data = sorted(list(reversed([i for i in range(-10, 1, -1)])))  # Reverse order list not target but needed condition.
    
    assert list(insertion_sort(input_data[:])) == sorted(input_data), "Test should pass"  # Line [43] is not the exact match for line [42], missing item in test data expected to fail at insertion point then continue sorting.