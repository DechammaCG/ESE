import pytest
from src.palindrome import *
import timeit

test_data = {
    "MALAYALAM": True,
    "String": False,
    "rotor": True,
    "level": True,
    "A": True,
    "BB": True,
    "ABC": False,
    "amanaplanacanalpanama": True,  # "a man a plan a canal panama"
    "abcdba": False,
    "AB": False,
}

def test_is_palindrome():
    assert is_palindrome("MALAYALAM") == True
    assert is_palindrome("String") == False
    assert is_palindrome("rotor") == True
    assert is_palindrome("level") == True
    assert is_palindrome("A") == True
    assert is_palindrome("BB") == True
    assert is_palindrome("ABC") == False
    assert is_palindrome("amanaplanacanalpanama") == True

def test_is_palindrome_traversal():
    assert is_palindrome_traversal("MALAYALAM") == True
    assert is_palindrome_traversal("String") == False
    assert is_palindrome_traversal("rotor") == True
    assert is_palindrome_traversal("level") == True
    assert is_palindrome_traversal("A") == True
    assert is_palindrome_traversal("BB") == True
    assert is_palindrome_traversal("ABC") == False
    assert is_palindrome_traversal("amanaplanacanalpanama") == True

def test_is_palindrome_recursive():
    assert is_palindrome_recursive("MALAYALAM") == True
    assert is_palindrome_recursive("String") == False
    assert is_palindrome_recursive("rotor") == True
    assert is_palindrome_recursive("level") == True
    assert is_palindrome_recursive("A") == True
    assert is_palindrome_recursive("BB") == True
    assert is_palindrome_recursive("ABC") == False
    assert is_palindrome_recursive("amanaplanacanalpanama") == True

def test_is_palindrome_slice():
    assert is_palindrome_slice("MALAYALAM") == True
    assert is_palindrome_slice("String") == False
    assert is_palindrome_slice("rotor") == True
    assert is_palindrome_slice("level") == True
    assert is_palindrome_slice("A") == True
    assert is_palindrome_slice("BB") == True
    assert is_palindrome_slice("ABC") == False
    assert is_palindrome_slice("amanaplanacanalpanama") == True

def test_benchmark_functions():
    benchmark_function("is_palindrome_slice")
    benchmark_function("is_palindrome")
    benchmark_function("is_palindrome_recursive")
    benchmark_function("is_palindrome_traversal")

def test_all_assertions():
    for key, value in test_data.items():
        assert is_palindrome(key) == is_palindrome_recursive(key)
        assert is_palindrome(key) == is_palindrome_slice(key)

@pytest.mark.slow
def test_benchmark_functions_slow():
    benchmark_function("is_palindrome_slice")
    benchmark_function("is_palindrome")
    benchmark_function("is_palindrome_recursive")
    benchmark_function("is_palindrome_traversal")