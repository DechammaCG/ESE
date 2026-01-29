from src.double_linear_search_recursion import *

def test_line_7():
    list_data = [1, 2, 3, 4, 5]
    key = 4
    assert search(list_data, key) == 3

def test_line_7_edge_case_left_greater_than_right():
    list_data = [1, 2, 3, 4, 5]
    key = 6
    assert search(list_data, key) == -1

def test_line_7_edge_case_key_equal_to_first_element():
    list_data = [1, 2, 3, 4, 5]
    key = 1
    assert search(list_data, key) == 0

def test_line_7_edge_case_key_equal_to_last_element():
    list_data = [1, 2, 3, 4, 5]
    key = 5
    assert search(list_data, key) == 4