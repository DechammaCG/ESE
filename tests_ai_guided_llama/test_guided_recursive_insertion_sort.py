import pytest
from src.recursive_insertion_sort import rec_insertion_sort, insert_next

def test_rec_insertion_duplicates():
    col = [1, 2, 1]
    rec_insertion_sort(col, len(col))
    assert col == [1, 1, 2]

def test_rec_insertion_negative():
    col = [2, 1, 0, -1, -2]
    rec_insertion_sort(col, len(col))
    assert col == [-2, -1, 0, 1, 2]

def test_rec_insertion_single():
    col = [1]
    rec_insertion_sort(col, len(col))
    assert col == [1]

def test_insert_next_basic():
    col = [3, 2, 4, 2]
    insert_next(col, 1)
    assert col == [2, 3, 4, 2]

def test_insert_next_no_change():
    col = [3, 2, 3]
    insert_next(col, 2)
    assert col == [3, 2, 3]

def test_insert_next_empty():
    col = []
    insert_next(col, 1)
    assert col == []