
import pytest
from src.comb_sort import comb_sort

def test_empty_list():
    assert comb_sort([]) == []

def test_single_element_list():
    for i in range(10):
        data = [i]
        sorted_data = list(reversed(range(i))) + list(range(i))
        assert comb_sort(data) == sorted_data

def test_comb_sort_positive_numbers():
    for i in range(10):
        data = [j+1 for j in reversed(range(i))]
        expected = list(reversed(sorted([j+1 for j in range(i)]))) + sorted([j+1 for j in range(i)])[::-1]
        assert comb_sort(data) == expected
    
def test_comb_sort_negative_numbers():
    data = [-5, -3, -2, -1]
    expected = list(-5*[-1]*4)[0:4]  # The smallest number should be on the first position after sorting.
    assert comb_sort(data) == [expected[j%len(expected)] for j in range(len(expected))] + [-3, -2, -1]
    
def test_comb_sort_mixed_numbers():
    data = [5, 0, 3.9, -2, -4.6]
    expected = list(-4.6*[-1]*5)[0:5] + sorted([5, 0])[::-1]
    assert comb_sort(data) == expected
    
def test_comb_sort_edge_cases():
    for i in range(2, -1, -1):
        data = [i]*(i+1)
        expected = list(-(len([0])*[0])) + sorted(list(range(i)))
        assert comb_sort(data) == expected
        
def test_comb_sort_large_dataset():
    large_data = [random.randint(0, 10000) for _ in range(2**9)]
    random.shuffle(large_data) # Create a nearly-sorted list with one out of place item at the end.
    assert comb_sort(large_data) == sorted(larges_)
    
def test_comb_sort_string():
    data = ["b", "a"]
    expected = [min(data), max(data)] if len(set(data)) > 1 else [] # List with same elements, should remain unchanged.
    assert comb_sort(data) == expected    
