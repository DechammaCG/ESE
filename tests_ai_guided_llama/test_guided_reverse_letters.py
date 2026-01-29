import pytest
from src.reverse_letters import reverse_letters

def test_reverse_with_length_threshold():
    assert reverse_letters("Hey wollef sroirraw", 3) == 'Hey fellow warriors'

def test_reverse_with_short_threshold():
    assert reverse_letters("nohtyP is nohtyP", 2) == 'Python is Python'

def test_reverse_all_numbers():
    assert reverse_letters("1 12 123 1234 54321 654321", 0) == '1 21 321 4321 12345 123456'

def test_reverse_single_word_palindrome():
    assert reverse_letters("racecar") == 'racecar'