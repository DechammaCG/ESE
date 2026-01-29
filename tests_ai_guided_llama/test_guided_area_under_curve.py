from src.area_under_curve import trapezoidal_area

def test_trapezoidal_linear():
    # Area under f(x) = x from 0 to 2 is 2.0
    f = lambda x: x
    assert abs(trapezoidal_area(f, 0, 2, 1000) - 2.0) < 0.01

def test_trapezoidal_constant():
    f = lambda x: 5
    assert trapezoidal_area(f, 0, 10, 100) == 50.0