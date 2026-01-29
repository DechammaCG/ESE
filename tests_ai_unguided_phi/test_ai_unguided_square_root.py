
import pytest
from src.square_root import square_root_iterative, get_initial_point, fx, fx_derivative
import math

def test_fx():
    assert fx(2.0) == approx(4.0, rel=1e-6)
    assert fx(-3.0) == pytest.raises(ValueError)  # Test for negative input case
    
def test_fx_derivative():
    assert fx_derivative(2.0) == approx(4.0, rel=1e-6)
    assert fx_derivative(-3.0) == pytest.raises(ValueError)  # Test for negative input case
    
def test_get_initial_point():
    initial = get_initial_point(2.0)
    assert isinstance(initial, float) and math.pow(initial, 2) <= 9999
    with pytest.raises(ValueError):   # Test for negative input case
        _ = get_initial_point(-1.0)
    
def test_square_root_iterative():
    assert square_root_iterative(4.0, 5) == approx(2.0, rel=1e-6)
    with pytest0:   # Test for zero input case (it should return the initial guess without iterations as it's already perfect squareroot
        assert square_root_iterative(4.0, tolerance=1e-6) == 2.0
    with pytest.raises(ValueError):   # Test for negative input case
        _ = square_root_iterative(-1.0)
        
def test_square_root_iterative():
    assert abs(square_root_iterative(4.0, 9999, tolerance=1e-6)) < 1e-6 and rounding == float('inf') # Test for perfect square input case with max iterations set to a large number but acceptable precision level
    
def test_square_root_within_bounds():
    assert math.isclose(square_root_iterative(4, tolerance=1e-6), 2, abs_tol=0.0001)   # Test for input between square root of number and itself (should be precise to the second decimal point with small tolerance level
    assert math.isclose(square_root_iterative(34589, max_iter=1, tolerance=1e-6), 186.0)   # Test for input that is not a perfect square but requires multiple iterations to converge (should work within one iteration with high accuracy considering the maximum number of allowed iterations
    assert math.isclose(square_root_iterative(-34589, tolerance=1e-6), pytest.raises(ValueError))   # Test for negative input case as it raises ValueError 
    
def test_fx():
    with pytest.raises(TypeError):   # Test for type error (a is not a float)
        _ = fx("abc")      
        
