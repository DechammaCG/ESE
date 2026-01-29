from src.longest_increasing_subsequence import longest_subsequence
import pytest

def test_longest_increasing_subsequence_with_sample_data():
    input_array = [10, 22, 9, 33, 21, 50, 41, 60, 80]
    expected_output = [10, 22, 33, 41, 60, 80]
    assert longest_subsequence(input_array) == expected_output

def test_longest_increasing_subsequence_with_empty_array():
    input_array = []
    expected_output = []
    assert longest_subsequence(input_array) == expected_output

def test_longest_increasing_subsequence_with_single_element_array():
    input_array = [10]
    expected_output = [10]
    assert longest_subsequence(input_array) == expected_output

def test_longest_increasing_subsequence_with_all_elements_equal():
    input_array = [1, 2, 3, 4, 5]
    expected_output = [1, 2, 3, 4, 5]
    assert longest_subsequence(input_array) == expected_output

def test_longest_increasing_subsequence_with_negative_numbers():
    input_array = [-10, -20, -30, -40, -50]
    expected_output = [-10]
    assert longest_subsequence(input_array) == expected_output

def test_longest_increasing_subsequence_with_duplicates():
    input_array = [1, 2, 2, 3, 4, 4, 5, 6, 6]
    expected_output = [1, 2, 3, 4, 5, 6]
    assert longest_subsequence(input_array) == expected_output

def test_longest_increasing_subsequence_with_sorted():
    input_array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    expected_output = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert longest_subsequence(input_array) == expected_output

def test_longest_increasing_subsequence_with_large_numbers():
    input_array = [1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000]
    expected_output = [1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000]
    assert longest_subsequence(input_array) == expected_output

def test_longest_increasing_subsequence_with_zero():
    input_array = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    expected_output = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    assert longest_subsequence(input_array) == expected_output

def test_longest_increasing_subsequence_with_all_zeros():
    input_array = [0, 0, 0, 0, 0, 0, 0, 0, 0]
    expected_output = [0]
    assert longest_subsequence(input_array) == expected_output