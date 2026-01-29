from src.bucket_sort import *
import pytest


def test_bucket_sort():
    assert bucket_sort([4, 5, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert bucket_sort([0, 1, -10, 15, 2, -2]) == [-10, -2, 0, 1, 2, 15]


@pytest.mark.parametrize("input_list", [
    [4.5, 5, 3.7, 2.9, 1.1],
    [1.2, 2.3, 3.1, 4.5, -0.6]
])
def test_bucket_sort_values(input_list):
    assert bucket_sort(input_list) == sorted(input_list)


@pytest.mark.parametrize("input_list", [
    [-10, -5, -2, -1],
    [15, 20, 25, 30, 35]
])
def test_bucket_sort_negative_values(input_list):
    assert bucket_sort(input_list) == sorted(input_list)

def test_bucket_sort_empty():
    assert bucket_sort([]) == []

def test_bucket_sort_single_element():
    assert bucket_sort([5]) == [5]

def test_bucket_sort_duplicates():
    assert bucket_sort([1, 2, 2, 3, 4, 4, 5]) == sorted(set([1, 2, 3, 4, 5]))

@pytest.mark.parametrize("input_list", [
    [-10.5, -5.6, -2.7],
    [15.1, 20.8, 25.9]
])
def test_bucket_sort_float_values(input_list):
    assert bucket_sort(input_list) == sorted(input_list)

@pytest.mark.parametrize("input_list", [
    [4.5, 5, 3.7, 2.9, 1.1],
    [-10, -5, -2, -1]
])
def test_bucket_sort_decimal_values(input_list):
    assert bucket_sort(input_list) == sorted(input_list)

@pytest.mark.parametrize("input_list", [
    [4.5, 5, 3.7, 2.9, 1.1],
    [-10, -5, -2, -1]
])
def test_bucket_sort_decimal_duplicate_values(input_list):
    assert bucket_sort([4.5, 5, 3.7, 2.9, 1.1] + [-10, -5, -2, -1]) == sorted([-10, -5, -2, -1, 1.1, 2.9, 3.7, 4.5, 5])

@pytest.mark.parametrize("input_list", [
    [4.5, 5, 3.7, 2.9, 1.1],
    [-10, -5, -2, -1]
])
def test_bucket_sort_decimal_negative_values(input_list):
    assert bucket_sort([-10.5, -5.6, -2.7] + [4.5, 5, 3.7, 2.9, 1.1]) == sorted([-10.5, -5.6, -2.7, 1.1, 2.9, 3.7, 4.5, 5])

def test_bucket_sort_list_with_negative_numbers_and_positive_numbers():
    assert bucket_sort([4.5, 5, 3.7, 2.9, 1.1, -10, -5, -2]) == sorted([-10, -5, -2, 1.1, 2.9, 3.7, 4.5, 5])

def test_bucket_sort_list_with_floats():
    assert bucket_sort([4.5, 5.5, 3.7, 2.9, 1.1]) == sorted([1.1, 2.9, 3.7, 4.5, 5.5])

def test_bucket_sort_list_with_duplicates():
    assert bucket_sort([4.5, 4.5, 5, 3.7, 2.9, 1.1]) == sorted(set([1.1, 2.9, 3.7, 4.5, 5]))

def test_bucket_sort_list_with_float_duplicates():
    assert bucket_sort([4.5, 4.5, 5.5, 3.7, 2.9, 1.1]) == sorted(set([1.1, 2.9, 3.7, 4.5, 5.5]))