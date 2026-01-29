import math
import pytest
from src.prime_numbers import *

def test_slow_primes():
    gen = slow_primes(100)
    assert list(gen) == [2, 3, 5, 7, 11, 13]
    for _ in range(1000):
        try:
            next(gen)
            raise AssertionError
        except StopIteration:
            pass

def test_primes():
    gen = primes(100)
    assert list(gen) == [2, 3, 5, 7, 11, 13]
    for _ in range(1000):
        try:
            next(gen)
            raise AssertionError
        except StopIteration:
            pass

def test_fast_primes():
    gen = fast_primes(100)
    assert list(gen) == [2, 3, 5, 7, 11, 13]
    for _ in range(1000):
        try:
            next(gen)
            raise AssertionError
        except StopIteration:
            pass

def test_benchmark():
    from timeit import timeit
    slow_setup = "from __main__ import slow_primes"
    primes_setup = "from __main__ import primes"
    fast_setup = "from __main__ import fast_primes"
    assert abs(timeit("slow_primes(1_000_000_000_000)", setup=slow_setup, number=100) - timeit("primes(1_000_000_000_000)", setup=primes_setup, number=100)) < 0.05
    assert abs(timeit("slow_primes(1_000_000_000_000)", setup=slow_setup, number=100) - timeit("fast_primes(1_000_000_000_000)", setup=fast_setup, number=100)) < 0.05

def test_input_validation():
    with pytest.raises(ValueError):
        for ret in primes(-1):
            assert len(primes(0)) == 0
    try:
        for ret in fast_primes(2):
            raise AssertionError
    except StopIteration:
        pass

