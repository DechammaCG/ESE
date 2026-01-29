import pytest
from src.bubble_sort import bubble_sort_iterative, bubble_sort_recursive

@pytest.mark.parametrize("sort_func", [bubble_sort_iterative, bubble_sort_recursive])
def test_bubble_sort_variants(sort_func):
    assert sort_func([0, 5, 2, 3, 2]) == [0, 2, 2, 3, 5]
    assert sort_func([-23, 0, 6, -4, 34]) == [-23, -4, 0, 6, 34]
    assert sort_func(['d', 'a', 'b', 'e']) == ['a', 'b', 'd', 'e']

def test_bubble_sort_empty():
    assert bubble_sort_iterative([]) == []