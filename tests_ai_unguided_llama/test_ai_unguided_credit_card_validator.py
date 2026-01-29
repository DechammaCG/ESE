from src.credit_card_validator import *

def test_validate_initial_digits():
    assert validate_initial_digits("371449635398431") == True
    assert validate_initial_digits("4111111111111111") == False
    assert validate_initial_digits("5105105105105100") == False
    assert validate_initial_digits("601151443154827") == False

def test_luhn_validation():
    assert luhn_validation("371449635398431") == True
    assert luhn_validation("4111111111111111") == False
    assert luhn_validation("5105105105105100") == False
    assert luhn_validation("601151443154827") == False

def test_validate_credit_card_number():
    assert validate_credit_card_number("371449635398431") == True
    assert validate_credit_card_number("4111111111111111") == False
    assert validate_credit_card_number("5105105105105100") == False
    assert validate_credit_card_number("601151443154827") == False

def test_validate_credit_card_number_edge_cases():
    assert validate_credit_card_number("") == False
    assert validate_credit_card_number("1234567890123456") == False
    assert validate_credit_card_number("1" * 16) == False
    assert validate_credit_card_number("1" * 17) == False

def test_validate_initial_digits_edge_cases():
    assert validate_initial_digits("a1") == False
    assert validate_initial_digits("1a") == False

def test_luhn_validation_edge_cases():
    assert luhn_validation("1234567890123456") == False
    assert luhn_validation("1" * 17) == False

def test_validate_credit_card_number_errors():
    with pytest.raises(ValueError):
        validate_credit_card_number("abc")

def test_validate_initial_digits_errors():
    with pytest.raises(ValueError):
        validate_initial_digits("abc")

def test_luhn_validation_errors():
    with pytest.raises(ValueError):
        luhn_validation("abc")

def test_validate_credit_card_number_type():
    with pytest.raises(TypeError):
        validate_credit_card_number(123)

def test_validate_initial_digits_type():
    with pytest.raises(TypeError):
        validate_initial_digits(123)

def test_luhn_validation_type():
    with pytest.raises(TypeError):
        luhn_validation(123)