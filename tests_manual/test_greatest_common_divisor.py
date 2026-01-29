from src.greatest_common_divisor import greatest_common_divisor, gcd_by_iterative

def test_gcd_recursive():
    assert greatest_common_divisor(24, 40) == 8
    assert greatest_common_divisor(-3, 9) == 3
    assert greatest_common_divisor(0, 5) == 5

def test_gcd_iterative():
    assert gcd_by_iterative(24, 40) == 8
    assert gcd_by_iterative(-3, -9) == 3
    assert gcd_by_iterative(11, 37) == 1