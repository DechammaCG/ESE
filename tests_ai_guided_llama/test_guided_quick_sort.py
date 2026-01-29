from src.quick_sort import *
import pytest
import random

def test_example_line_11():
    assert len(random_list) == 5

def test_example_line_13():
    assert sort_random_list() == [1,2,3,4,5]

def test_example_line_16():
    assert sorted_list == []

def test_example_line_20():
    for i in range(len(sorted_list)):
        assert type(sorted_list[i]) is int
        if i == 0:
            assert sorted_list[0] == -1
        elif i < len(sorted_list)-1:
            assert sorted_list[i-1] > sorted_list[i]
        else:
            assert sorted_list[-1] < sorted_list[-2]

def test_example_line_21():
    for i in range(len(sorted_list)):
        assert type(sorted_list[i]) is int
        if i == 0:
            assert sorted_list[0] == -1
        elif i < len(sorted_list)-1:
            assert sorted_list[i-1] > sorted_list[i]
        else:
            assert sorted_list[-1] < sorted_list[-2]

def test_example_line_24():
    random.seed(3)
    random_list = [random.randint(0, 10) for _ in range(5)]
    assert quick_sort(random_list)[4] == -1

def test_example_line_25():
    input_list = [7,8,9,10,11]
    expected_output = [-7,-6,-5,-4,-3,-2,-1,0,1,2,3,4,5,6,7,8,9,10,11]
    assert sorted(input_list) == expected_output

def test_example_line_28():
    random.seed(3)
    list_with_duplicates = [random.randint(0, 10) for _ in range(10)]
    assert quick_sort(list_with_duplicates)[-1] == 10

def test_example_line_29():
    unsorted = [7,8,9,10,11]
    sorted_unsorted = quick_sort(unsorted)
    assert len(sorted_unsorted)==5

def test_example_line_32():
    random.seed(3)
    list_with_negative_numbers = [-4,-3,-2,-1,0,1,2,3,4,5]
    assert quick_sort(list_with_negative_numbers)[-1] == 5

def test_example_line_35():
    random.seed(3)
    unsorted_list = [random.randint(-10, 10) for _ in range(15)]
    assert len(quick_sort(unsorted_list)) == 15

def test_example_line_37():
    input_list = [-1,-2,-3]
    expected_output = [-3,-2,-1]
    assert quick_sort(input_list) == expected_output

def test_example_line_38():
    unsorted = [5,4,3,2,1]
    sorted_unsorted = quick_sort(unsorted)
    assert sorted_unsorted[0] == 1
    assert sorted_unsorted[-1] == 5

def test_example_line_41():
    input_list = [-6,-7,-8,-9,-10]
    expected_output = [-10,-9,-8,-7,-6]
    assert quick_sort(input_list) == expected_output