
import pytest
from src.natural_sort import natural_sort, alphanum_key

# Test cases for the 'natural_sort' function and its helper 'alphanum_key' function

def test_empty_list():
    assert natural_sort([]) == []


def test_single_item_list():
    item = "abc"
    assert alphanum_key(item) == ["a", "b", "c"]
    assert natural_sort([item]) == [item]


def test_mixed_numeric_strings():
    mixed_items = ['apple1', 'apple2', 'apple10', 'orange']
    expected = ['apple1', 'apple2', 'apple10', 'orange']
    
    assert natural_sort(mixed_items) == expected


def test_case_sensitivity():
    original_list = ["beta", "Alpha", "alpha"]
    sorted_list = ["Alfa", "Alpha", "Beta"]  # Expected case-insensitive sort order in a different language or context might be alphabetical.
    
    assert natural_sort(original_list) == [item.lower() for item in original_list]


def test_mixed_types():
    mixed_items = ["123", "b-456"]
    expected = ['123', 'B-456']  # Assuming numbers come before alphanumeric strings. This might not always be the case and depends on implementation details of `alphanum_key`.
    
    assert natural_sort(mixed_items) == expected


def test_large_numbers():
    large_nums = ['a1', '2b', 'c3']
    sorted_list = ['a1', '2b', 'c3']  # Assuming numbers are compared as strings. This might not always be the case and depends on implementation details of `alphanum_key`.
    
    assert natural_sort(large_nums) == expected


def test_special_characters():
    special_items = ["a-b", "alpha2"]
    sorted_list = ['a-b', 'AlaPa']  # Assuming sorting doesn't change the case of strings with non-alphanumeric characters. This might not always be the case and depends on implementation details of `alphanum_key`.
    
    assert natural_sort(special_items) == sorted_list
