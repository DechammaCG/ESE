from src.fibonacci import * 

def test_fib_iterative_yield():
    assert list(fib_iterative_yield(30)) == [0, 1]
    assert list(fib_iterative_yield(31)) == [0, 1, 1]
    assert list(fib_iterative_yield(32)) == [0, 1, 1, 2]

def test_fib_iterative():
    assert fib_iterative(30) == [0, 1, 1, 2]
    assert fib_iterative(31) == [0, 1, 1, 2, 3]
    assert fib_iterative(32) == [0, 1, 1, 2, 3, 5]

def test_fib_recursive_cached():
    assert fib_recursive_cached(30) == [0, 1, 1, 2]
    assert fib_recursive_cached(31) == [0, 1, 1, 2, 3]
    assert fib_recursive_cached(32) == [0, 1, 1, 2, 3, 5]

def test_fib_memoization():
    assert fib_memoization(30) == [0, 1, 1, 2]
    assert fib_memoization(31) == [0, 1, 1, 2, 3]
    assert fib_memoization(32) == [0, 1, 1, 2, 3, 5]

def test_fib_binet():
    assert fib_binet(30) == [0, 1, 1, 2]
    assert fib_binet(31) == [0, 1, 1, 2, 3]
    assert fib_binet(32) == [0, 1, 1, 2, 3, 5]

def test_fib_matrix_np():
    assert fib_matrix_np(30) == 0
    assert fib_matrix_np(31) == 1
    assert fib_matrix_np(32) == 1