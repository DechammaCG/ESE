import pytest
from src.fibonacci import *

def test_fib_iterative_yield():
    assert list(fib_iterative_yield(10)) == [0, 1, 1, 2, 3, 5, 8]

def test_fib_iterative():
    assert len(fib_iterative(20)) == 21
    for i in range(len(fib_iterative(20))):
        assert fib_iterative(20)[i] == fib_iterative_yield(i+1)[-1]

def test_fib_recursive_term():
    def fib_recursive_term_mocked(*args):
        return args[-1]
    with pytest.raises(ValueError):
        fib_recursive_term(-1)
    assert fib_recursive_term_mocked(0) == 0
    assert fib_recursive_term_mocked(1) == 1
    assert len(fib_recursive(10)) == 11

def test_fib_recursive_cached():
    cache = []
    def fib_recursive_cached_mocked(*args):
        if args[0] not in cache:
            result = fib_recursive_cached_mocked_mocked(args[0])
            cache.append((args[0], result))
        return cache[-1][1]
    with pytest.raises(ValueError):
        fib_recursive_cached(-1)
    assert len(fib_recursive_cached(10)) == 11
    for i in range(len(fib_recursive_cached(10))):
        assert fib_recursive_cached_mocked(i) == fib_recursive_cached_mocked_mocked(i)

def test_fib_memoization():
    cache = []
    def fib_memoization_mocked(*args):
        if args[0] not in cache:
            result = fib_memoization_mocked_mocked(args[0])
            cache.append((args[0], result))
        return cache[-1][1]
    with pytest.raises(ValueError):
        fib_memoization(-1)
    assert len(fib_memoization(10)) == 11
    for i in range(len(fib_memoization(10))):
        assert fib_memoization_mocked(i) == fib_memoization_mocked_mocked(i)

def test_fib_binet():
    with pytest.raises(ValueError):
        fib_binet(-1)
    assert len(fib_binet(20)) == 21

def test_matrix_pow_np():
    m = np.array([[2, 0], [0, 3]], dtype=int)
    power = 5
    result = matrix_pow_np(m, power)
    assert result[0][0] == (2 ** power + 1) % 6

def test_fib_matrix_np():
    with pytest.raises(ValueError):
        fib_matrix_np(-1)
    assert len(fib_matrix_np(10)) == 11