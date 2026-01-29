from src.natural_sort import *
import pytest

def test_natural_sort_input_list():
    example1 = ['2 ft 7 in', '1 ft 5 in', '10 ft 2 in', '2 ft 11 in', '7 ft 6 in']
    assert natural_sort(example1) == ['1 ft 5 in', '2 ft 7 in', '2 ft 11 in', '7 ft 6 in', '10 ft 2 in']

def test_natural_sort_string():
    example = 'Elm12'
    expected_result = ['elm0', 'elm1', 'Elm2', 'elm9', 'elm10', 'Elm11', 'Elm12', 'elm13']
    assert natural_sort([example]) == expected_result

def test_natural_sort_empty_list():
    assert natural_sort([]) == []

def test_natural_sort_single_element_list():
    example = ['a1']
    assert natural_sort([example]) == ['a1']

def test_natural_sort_non_string_input():
    with pytest.raises(TypeError):
        natural_sort(['hello', 123])

def test_natural_sort_non_list_input():
    with pytest.raises(TypeError):
        natural_sort('hello')

def test_natural_sort_none_input():
    with pytest.raises(ValueError):
        natural_sort(None)

def test_natural_sort_invalid_key():
    def invalid_alphanum_key(key):
        return [1, 2, 'a']

    with pytest.raises(KeyError):
        sorted(['hello', 'world'], key=invalid_alphanum_key)