import pytest
import math
from src.square_root import square_root_iterative

def test_square_root_positive_integers():
    """Validates square root for perfect square integers."""
    assert square_root_iterative(4) == 2.0
    assert square_root_iterative(100) == 10.0

def test_square_root_floating_point():
    """Validates approximation for floating point numbers."""
    # Using math.isclose for floating point comparison
    assert math.isclose(square_root_iterative(3.2), 1.788854381999832, rel_tol=1e-14)
    assert math.isclose(square_root_iterative(140), 11.832159566199232, rel_tol=1e-14)

def test_square_root_large_range_accuracy():
    """Validates accuracy across a range of numbers against math.sqrt."""
    for i in range(50):
        assert abs(square_root_iterative(float(i)) - math.sqrt(i)) <= 1e-14

def test_square_root_negative_input_error():
    """Validates ValueError for negative inputs."""
    with pytest.raises(ValueError, match="math domain error"):
        square_root_iterative(-1)