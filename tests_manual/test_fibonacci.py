import pytest
from src.fibonacci import fib_iterative_yield, fib_recursive, fib_matrix_np

def test_fib_standard():
    assert list(fib_iterative_yield(5)) == [0, 1, 1, 2, 3, 5]
    assert fib_recursive(10) == 55
    assert fib_matrix_np(8) == 21

def test_fib_errors():
    with pytest.raises(ValueError):
        fib_recursive(-1)
    with pytest.raises(ValueError):
        fib_matrix_np(-5)