import pytest
from src.linear_search import linear_search, rec_linear_search

def test_linear_search():
    arr = [1, 5, 8, 10]
    assert linear_search(arr, 8) == 2
    assert linear_search(arr, 99) == -1

def test_recursive_linear_search():
    arr = [10, 20, 30]
    assert rec_linear_search(arr, 0, 2, 20) == 1
    with pytest.raises(Exception, match="Invalid upper or lower bound"):
        rec_linear_search(arr, -1, 5, 20)