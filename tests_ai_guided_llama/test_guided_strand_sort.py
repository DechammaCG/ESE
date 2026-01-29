from src.strand_sort import *

def test_strand_sort():
    assert strand_sort([4, 3, 5, 1, 2], reverse=True) == [5, 4, 3, 2, 1]
    assert strand_sort([4, 3, 5, 1, 2], solution=[0, 2]) == [1, 2, 3, 4, 5]

def test_repeated_call():
    arr = [4, 3, 5, 1, 2]
    strand_sort(arr)
    assert arr == []
    
    arr = [4, 3, 5, 1, 2]
    strand_sort(arr)
    assert arr == []