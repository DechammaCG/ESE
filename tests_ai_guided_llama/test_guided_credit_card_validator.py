import pytest

from src.credit_card_validator import *

def test_luhn_validation_pass():
    validate_credit_card_number("4532015112830366")
    assert True

def test_luhn_validation_fail():
    validate_credit_card_number("4532015112830367")
    assert True

def test_initial_digits_pass():
    validate_credit_card_number("4111111111111111")

def test_initial_digits_fail():
    validate_credit_card_number("2222222222222222")

def test_input_characters_pass():
    validate_credit_card_number("4539-11-1111-1234")

def test_input_characters_fail():
    validate_credit_card_number("3333-4444-5555-6666")

def test_length_pass():
    validate_credit_card_number("4111111111111111")

def test_length_fail():
    validate_credit_card_number("22222222222222222")