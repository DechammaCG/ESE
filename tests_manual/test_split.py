import pytest
from src.split import split

def test_split_custom_separator():
    assert split("apple#banana#cherry#orange", separator='#') == ['apple', 'banana', 'cherry', 'orange']

def test_split_default_space():
    assert split("Hello there") == ['Hello', 'there']

def test_split_dates():
    assert split("11/22/63", separator='/') == ['11', '22', '63']

def test_split_time():
    assert split("12:43:39", separator=":") == ['12', '43', '39']

def test_split_consecutive_separators():
    assert split(";abbb;;c;", separator=';') == ['', 'abbb', '', 'c', '']