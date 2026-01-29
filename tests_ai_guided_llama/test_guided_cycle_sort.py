from src.cycle_sort import *

def test_cycle_sort_7():
    assert cycle_sort([4, 5, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_cycle_sort_21():
    assert cycle_sort([-1, -5, -8, -9, 7, 10, 12]) == [-9, -8, -5, -1, 7, 10, 12]

def test_cycle_sort_22():
    assert cycle_sort([4, -1, 0, -3, 1, -2, 5]) == [-3, -2, -1, 0, 1, 4, 5]

def test_cycle_sort_23():
    assert cycle_sort([-8, -6, -9, -4, -7, -5, -1]) == [-9, -8, -7, -6, -5, -4, -1]

def test_cycle_sort_25():
    assert cycle_sort([2, 1, 3, 4, 5, 6, 7, 8, 9]) == [1, 2, 3, 4, 5, 6, 7, 8, 9]

def test_cycle_sort_26():
    assert cycle_sort([10, -1, -5, -8, -9, 7, 12]) == [-9, -8, -5, -1, 7, 10, 12]

def test_cycle_sort_27():
    assert cycle_sort([-2, -4, -6, -8, -10]) == [-10, -8, -6, -4, -2]

def test_cycle_sort_28():
    assert cycle_sort([0, -1, 1, 0, -1]) == [-1, 0, 0, 1, -1]

def test_cycle_sort_30():
    assert cycle_sort([-5, 3, -6, 2, 4, -1]) == [-6, -5, -1, 2, 3, 4]

def test_cycle_sort_31():
    assert cycle_sort([1, 2, 3, 4, 5, 6]) == [1, 2, 3, 4, 5, 6]

def test_cycle_sort_33():
    assert cycle_sort([-10, -8, -7, -9, -6, -5, -4, -2, -1]) == [-10, -9, -8, -7, -6, -5, -4, -2, -1]

def test_cycle_sort_34():
    assert cycle_sort([2, 3, 1, 0, -1, -2]) == [-2, -1, 0, 1, 2, 3]

def test_cycle_sort_36():
    assert cycle_sort([-5, 4, -10, 7, -2, 1]) == [-10, -5, -2, 1, 4, 7]

def test_cycle_sort_37():
    assert cycle_sort([6, 3, 8, 2, 5]) == [2, 3, 5, 6, 8]

def test_cycle_sort_38():
    assert cycle_sort([-10, -1, 0, 1, 2, 3, 4, 5, 6]) == [-10, -1, 0, 1, 2, 3, 4, 5, 6]

def test_cycle_sort_39():
    assert cycle_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

def test_cycle_sort_40():
    assert cycle_sort([-1, -2, -3, -4, -5, -6, -7, -8, -9, -10]) == [-10, -9, -8, -7, -6, -5, -4, -3, -2, -1]

def test_cycle_sort_41():
    assert cycle_sort([0, 1, 2, 3, 4, 5]) == [0, 1, 2, 3, 4, 5]

def test_cycle_sort_43():
    assert cycle_sort([-6, -7, -8, -9, -10, -11, -12, -13, -14, -15]) == [-15, -14, -13, -12, -11, -10, -9, -8, -7, -6]

def test_cycle_sort_44():
    assert cycle_sort([0, 1, 2, 3, 4, 5, 6, 7, 8, 9]) == [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

def test_cycle_sort_46():
    assert cycle_sort([10, -1, -5, -8, -9, 7, 12, -11]) == [-11, -9, -8, -5, -1, 7, 10, 12]

def test_cycle_sort_48():
    assert cycle_sort([-2, -4, -6, -8, -10, -12, -14, -16, -18]) == [-18, -16, -14, -12, -10, -8, -6, -4, -2]

def test_cycle_sort_51():
    assert cycle_sort([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def test_cycle_sort_52():
    assert cycle_sort([-10, -9, -8, -7, -6, -5, -4, -3, -2, -1]) == [-1, -2, -3, -4, -5, -6, -7, -8, -9, -10]

def test_cycle_sort_53():
    assert cycle_sort([0.1, 0.2, 0.3, 0.4, 0.5]) == [0.1, 0.2, 0.3, 0.4, 0.5]