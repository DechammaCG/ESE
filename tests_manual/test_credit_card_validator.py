import pytest
from src.credit_card_validator import (
    validate_credit_card_number, 
    validate_initial_digits, 
    luhn_validation
)

def test_initial_digits():
    # Should accept 34, 35, 37, 4, 5, 6
    assert validate_initial_digits("4111111111111111") is True
    assert validate_initial_digits("3400000000000") is True
    assert validate_initial_digits("1200000000000") is False

def test_luhn_logic():
    # Known valid and invalid Luhn numbers
    assert luhn_validation("79927398713") is True
    assert luhn_validation("41111111111111") is False

def test_full_validator_workflow(capsys):
    # Testing the main wrapper function
    # Valid Visa
    assert validate_credit_card_number("4111111111111111") is True
    
    # Invalid length
    assert validate_credit_card_number("12345") is False
    out, _ = capsys.readouterr()
    assert "because of its length" in out

    # Non-numerical
    assert validate_credit_card_number("411111111111111A") is False
    out, _ = capsys.readouterr()
    assert "it has nonnumerical characters" in out