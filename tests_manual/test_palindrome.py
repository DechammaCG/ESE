import pytest
from src.palindrome import (
    is_palindrome, 
    is_palindrome_recursive, 
    is_palindrome_slice, 
    is_palindrome_traversal,
    test_data
)

@pytest.mark.parametrize("word, expected", test_data.items())
def test_palindrome_standard(word, expected):
    assert is_palindrome(word) is expected

@pytest.mark.parametrize("word, expected", test_data.items())
def test_palindrome_recursive(word, expected):
    assert is_palindrome_recursive(word) is expected

@pytest.mark.parametrize("word, expected", test_data.items())
def test_palindrome_slice(word, expected):
    assert is_palindrome_slice(word) is expected

@pytest.mark.parametrize("word, expected", test_data.items())
def test_palindrome_traversal(word, expected):
    assert is_palindrome_traversal(word) is expected