from src.comb_sort import *

def test_22():
    assert comb_sort([4, 2, 7, 1]) == [1, 2, 4, 7]

def test_34():
    assert comb_sort([]) == []

def test_35():
    assert comb_sort([-3, -1, 0, 2]) == [-3, -1, 0, 2]

def test_36():
    assert comb_sort([5, 8, 9, 7]) == [5, 7, 8, 9]

def test_38():
    assert comb_sort([-4, -6, -2, -1]) == [-4, -6, -2, -1]

def test_40():
    assert comb_sort([0, 10, 20, 30, 40]) == [0, 10, 20, 30, 40]

def test_41():
    assert comb_sort([-15, -13, -12, -11, -9]) == [-15, -13, -12, -11, -9]

def test_42():
    assert comb_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

def test_44():
    assert comb_sort([-7, -6, -5, -4, -3]) == [-7, -6, -5, -4, -3]

def test_45():
    assert comb_sort([0, 1, 2, 3, 4]) == [0, 1, 2, 3, 4]

def test_46():
    assert comb_sort([-10, -9, -8, -7, -6]) == [-10, -9, -8, -7, -6]

def test_48():
    assert comb_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_49():
    assert comb_sort([-11, -10, -9, -8, -7]) == [-11, -10, -9, -8, -7]

def test_50():
    assert comb_sort([0, -1, -2, -3, -4]) == [0, -1, -2, -3, -4]

def test_52():
    assert comb_sort([-5, -6, -7, -8, -9]) == [-9, -8, -7, -6, -5]

def test_55():
    assert comb_sort([10, 20, 30, 40, 50]) == [10, 20, 30, 40, 50]

def test_56():
    assert comb_sort([-15, -16, -17, -18, -19]) == [-19, -18, -17, -16, -15]

def test_58():
    assert comb_sort([0, -5, -10, -15, -20]) == [0, -5, -10, -15, -20]

def test_60():
    assert comb_sort([-25, -24, -23, -22, -21]) == [-25, -24, -23, -22, -21]

def test_61():
    assert comb_sort([1, 2, 3, 4, 5, 6]) == [1, 2, 3, 4, 5, 6]

def test_62():
    assert comb_sort([-30, -31, -32, -33, -34]) == [-34, -33, -32, -31, -30]