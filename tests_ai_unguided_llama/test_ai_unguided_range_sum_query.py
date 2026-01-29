from src.range_sum_query import *

def test_prefix_sum():
    array = [1, 4, 6, 2, 61, 12]
    queries = [(2, 5), (1, 5), (3, 4)]
    expected_output = [81, 85, 63]
    
    assert prefix_sum(array, queries) == expected_output

def test_prefix_sum_with_zero():
    array = [0, 0, 0, 0, 0, 0]
    queries = [(2, 5), (1, 5), (3, 4)]
    expected_output = [0, 0, 0]
    
    assert prefix_sum(array, queries) == expected_output

def test_prefix_sum_with_negative_number():
    array = [-1, -2, -3, -4, -5, -6]
    queries = [(2, 5), (1, 5), (3, 4)]
    expected_output = [1, 0, -9]
    
    assert prefix_sum(array, queries) == expected_output

def test_prefix_sum_with_single_element():
    array = [10]
    queries = [(1, 1)]
    expected_output = [10]

    assert prefix_sum(array, queries) == expected_output

def test_prefix_sum_with_empty_array():
    array = []
    queries = []
    expected_output = []

    assert prefix_sum(array, queries) == expected_output

def test_prefix_sum_with_single_query():
    array = [1]
    queries = [(0, 0)]
    expected_output = [1]

    assert prefix_sum(array, queries) == expected_output