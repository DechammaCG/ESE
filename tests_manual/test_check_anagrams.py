import pytest
# In tests_manual/test_manual_anagrams.py
import sys
import os

# This line forces the project root into the path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.check_anagrams import check_anagrams

def test_standard_anagram():
    assert check_anagrams('Silent', 'Listen') is True

def test_anagram_with_spaces():
    assert check_anagrams('This is a string', 'Is this a string') is True

def test_anagram_with_uneven_spaces():
    assert check_anagrams('This is    a      string', 'Is     this a string') is True

def test_not_an_anagram():
    assert check_anagrams('There', 'Their') is False