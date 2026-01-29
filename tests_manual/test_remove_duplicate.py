import pytest
from src.remove_duplicate import remove_duplicates

def test_remove_duplicate_standard():
    assert remove_duplicates("Python is great and Java is also great") == 'Java Python also and great is'

def test_remove_duplicate_extra_spaces():
    assert remove_duplicates("Python   is      great and Java is also great") == 'Java Python also and great is'