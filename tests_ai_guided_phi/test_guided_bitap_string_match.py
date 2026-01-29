import pytest
from src.bitap_string_match import bitap_string_match

def test_bitap_standard_match():
    assert bitap_string_match('abdabababc', 'ababc') == 5

def test_bitap_repeated_char():
    assert bitap_string_match('aaaaaaaaaaaaaaaaaa', 'a') == 0

def test_bitap_full_string_match():
    assert bitap_string_match('zxywsijdfosdfnso', 'zxywsijdfosdfnso') == 0

def test_bitap_empty_pattern():
    assert bitap_string_match('abdabababc', '') == 0

def test_bitap_single_char_end():
    assert bitap_string_match('abdabababc', 'c') == 9

def test_bitap_no_match_long():
    assert bitap_string_match('abdabababc', 'fofosdfo') == -1

def test_bitap_no_match_short():
    assert bitap_string_match('abdab', 'fofosdfo') == -1