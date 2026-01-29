from src.abs import *

def test_abs_val():
    assert abs_val(0) == 0
    assert abs_val(34) == 34
    assert abs_val(-100000000000) == 100000000000

    a = [-3, -1, 2, -11]
    assert abs_max(a) == -11
    assert abs_max_sort(a) == -11
    assert abs_min(a) == -1

def test_abs_max_empty_sequence():
    with pytest.raises(ValueError):
        abs_max([])

def test_abs_min_empty_sequence():
    with pytest.raises(ValueError):
        abs_min([])

def test_abs_max_negative_number():
    a = [-3, 4]
    assert abs_max(a) == 4

def test_abs_min_negative_number():
    a = [-3, -2]
    assert abs_min(a) == -2

def test_abs_val_error():
    with pytest.raises(TypeError):
        abs_val("a")

def test_abs_max_sort_empty_sequence():
    with pytest.raises(ValueError):
        abs_max_sort([])

def test_abs_min_sort_empty_sequence():
    with pytest.raises(ValueError):
        abs_min_sort([])