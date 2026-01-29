from src.insertion_sort import *

def test_input_data():
    unsorted = [4, 2, 5, 1, 3]
    assert insertion_sort(unsorted) == [1, 2, 3, 4, 5]

def test_input_data_16():
    unsorted = [10, 9, 8, 7, 6]
    assert insertion_sort(unsorted) == [6, 7, 8, 9, 10]

def test_input_data_17():
    unsorted = [-1, -2, -3, -4, -5]
    assert insertion_sort(unsorted) == [-5, -4, -3, -2, -1]

def test_input_data_20():
    unsorted = [1.0, 0.5, 0.25, 0.125]
    assert insertion_sort(unsorted) == [0.125, 0.125, 0.25, 0.5]

def test_input_data_24():
    unsorted = ['a', 'b', 'c', 'd']
    assert insertion_sort(unsorted) == ['a', 'b', 'c', 'd']

def test_input_data_27():
    unsorted = [True, False, True]
    assert insertion_sort(unsorted) == [False, False, True]

def test_input_data_53():
    unsorted = [3, 1, 2]
    assert insertion_sort(unsorted) == [1, 2, 3]

def test_input_data_54():
    unsorted = [-4, -5, -6]
    assert insertion_sort(unsorted) == [-6, -5, -4]

def test_input_data_55():
    unsorted = ['e', 'd', 'c']
    assert insertion_sort(unsorted) == ['c', 'd', 'e']

def test_input_data_56():
    unsorted = [7, 8, 9]
    assert insertion_sort(unsorted) == [7, 8, 9]

def test_input_data_57():
    unsorted = [-10, -11, -12]
    assert insertion_sort(unsorted) == [-12, -11, -10]

def test_input_data_58():
    unsorted = ['z', 'y', 'x']
    assert insertion_sort(unsorted) == ['x', 'y', 'z']

def test_input_data_59():
    unsorted = [1.5, 2.25, 3.125]
    assert insertion_sort(unsorted) == [1.125, 2.25, 3.125]

def test_input_data_62():
    unsorted = ['h', 'g', 'f']
    assert insertion_sort(unsorted) == ['f', 'g', 'h']

def test_input_data_63():
    unsorted = [-20, -19, -18]
    assert insertion_sort(unsorted) == [-20, -19, -18]

def test_input_data_65():
    unsorted = [5.0, 4.25, 3.75]
    assert insertion_sort(unsorted) == [3.75, 4.25, 5.0]

def test_input_data_67():
    unsorted = ['i', 'j', 'k']
    assert insertion_sort(unsorted) == ['i', 'j', 'k']

def test_input_data_68():
    unsorted = [-30, -29, -28]
    assert insertion_sort(unsorted) == [-30, -29, -28]

def test_input_data_69():
    unsorted = [6.75, 7.5, 8.25]
    assert insertion_sort(unsorted) == [6.75, 7.5, 8.25]