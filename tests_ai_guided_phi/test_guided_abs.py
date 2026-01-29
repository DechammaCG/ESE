import pytest
from src.abs import abs_val, abs_min, abs_max, abs_max_sort

def test_abs_val():
    assert abs_val(-5.1) == 5.1
    assert abs_val(5.1) == 5.1
    assert abs_val(0) == 0

def test_abs_min_max():
    data = [3, -10, -2, 0, 5]
    assert abs_min(data) == 0
    assert abs_max(data) == -10
    assert abs_max_sort(data) == -10

def test_abs_empty_lists():
    with pytest.raises(ValueError, match="empty sequence"):
        abs_min([])
    with pytest.raises(ValueError, match="empty sequence"):
        abs_max([])