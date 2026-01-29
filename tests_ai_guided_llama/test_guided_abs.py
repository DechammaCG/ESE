from src.abs import *

def test_abs_val_42():
    assert abs_val(-34) == 34

def test_abs_val_50():
    a = [50]
    assert abs_min(a) == 50
    assert abs_max(a) == 50

def test_abs_val_51():
    assert abs_val(51) == 51

def test_abs_val_52():
    a = [1.5, 2, 3]
    assert abs_val(a[0]) < abs_val(a[1])
    assert abs_val(a[1]) < abs_val(a[2])

def test_abs_val_54():
    assert abs_val(54) == 54

def test_abs_val_55():
    a = [51, 52.5]
    assert abs_min(a) == 51
    assert abs_max(a) == 52.5

def test_abs_val_56():
    assert abs_val(56) == 56

def test_abs_val_57():
    a = [-1, -2]
    assert abs_val(a[0]) < abs_val(a[1])

def test_abs_val_61():
    assert abs_val(-34.5) == 34.5

def test_abs_val_62():
    a = [56, 55, 51]
    assert abs_max_sort(a) == 56