import pytest
from src.square_root import *

def test_fx_derivative():
    assert 2.0 == fx_derivative(1.0)

def test_get_initial_point():
    assert 2.0 == get_initial_point(4.0)
    assert 3.0 == get_initial_point(9.0)

def test_square_root_iterative_positive_a():
    result = square_root_iterative(16.0, max_iter=9999, tolerance=1e-14)
    assert round(result, 4) == 4.0



