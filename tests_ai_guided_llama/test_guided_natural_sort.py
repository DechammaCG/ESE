from src.natural_sort import *

def test_natural_sort_example1():
    assert sorted(['2 ft 7 in', '1 ft 5 in', '10 ft 2 in', '2 ft 11 in', '7 ft 6 in']) == natural_sort(['2 ft 7 in', '1 ft 5 in', '10 ft 2 in', '2 ft 11 in', '7 ft 6 in'])
    assert sorted(natural_sort(['2 ft 7 in', '1 ft 5 in', '10 ft 2 in', '2 ft 11 in', '7 ft 6 in'])) == ['1 ft 5 in', '2 ft 7 in', '2 ft 11 in', '7 ft 6 in', '10 ft 2 in']

def test_natural_sort_example2():
    assert sorted(['Elm11', 'Elm12', 'Elm2', 'elm0', 'elm1', 'elm10', 'elm13', 'elm9']) == natural_sort(['Elm11', 'Elm12', 'Elm2', 'elm0', 'elm1', 'elm10', 'elm13', 'elm9'])
    assert sorted(natural_sort(['Elm11', 'Elm12', 'Elm2', 'elm0', 'elm1', 'elm10', 'elm13', 'elm9'])) == ['elm0', 'elm1', 'Elm2', 'elm9', 'elm10', 'Elm11', 'Elm12', 'elm13']

def test_natural_sort_empty():
    assert sorted(natural_sort([])) == []

def test_natural_sort_single_element():
    assert sorted(natural_sort(['apple'])) == ['apple']

def test_natural_sort_multiple_elements():
    assert sorted(natural_sort(['a', 'b', 'c'])) == ['a', 'b', 'c']