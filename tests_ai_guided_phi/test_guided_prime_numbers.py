from src.prime_numbers import slow_primes, primes, fast_primes

def test_primes_generators():
    limit = 10
    expected = [2, 3, 5, 7]
    assert list(slow_primes(limit)) == expected
    assert list(primes(limit)) == expected
    assert list(fast_primes(limit)) == expected

def test_primes_empty_cases():
    assert list(fast_primes(1)) == []
    assert list(fast_primes(-10)) == []