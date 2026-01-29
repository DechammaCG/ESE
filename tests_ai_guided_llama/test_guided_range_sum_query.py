from src.range_sum_query import *

def test_prefix_sum():
    array = [1, 4, 6, 2, 61, 12]
    queries = [(0, 5), (1, 5), (3, 4)]
    assert prefix_sum(array, queries) == [81, 85, 63]

def test_prefix_sum_2():
    array = [10, 20, 30, 40, 50]
    queries = [(0, 4), (2, 4), (1, 3)]
    assert prefix_sum(array, queries) == [80, 60, 30]

def test_prefix_sum_3():
    array = [100, 200, 300, 400, 500]
    queries = [(0, 5), (2, 6), (4, 7)]
    assert prefix_sum(array, queries) == [750, 800, 700]