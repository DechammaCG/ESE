from src.area_under_curve import *

def test_trapezoidal_area_with_constant_function():
    def f(x):
        return 1
    assert round(trapezoidal_area(f, -5, 5)) == 25.0

def test_trapezoidal_area_with_quadratic_function():
    def f(x):
        return x**2 + x
    assert round(trapezoidal_area(f, -5, 5)) == 52.50000000000001

def test_trapezoidal_area_with_large_number_of_steps():
    def f(x):
        return x**3 + x**2
    assert round(trapezoidal_area(f, -5, 5, steps=1000000)) == 1048576.0

def test_trapezoidal_area_edge_case_zero_steps():
    def f(x):
        return x**3 + x**2
    with pytest.raises(ZeroDivisionError):
        trapezoidal_area(f, -5, 5, steps=0)

def test_trapezoidal_area_negative_start_value():
    def f(x):
        return x**2 + x
    assert round(trapezoidal_area(f, -3, 5)) == 23.50000000000001

def test_trapezoidal_area_negative_end_value():
    def f(x):
        return x**2 + x
    assert round(trapezoidal_area(f, -3, -5)) == 6.499999999999999

def test_trapezoidal_area_zero_start_value():
    def f(x):
        return x**3 + x**2
    assert round(trapezoidal_area(f, 0, 5)) == 15.50000000000001