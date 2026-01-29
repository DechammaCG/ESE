
import pytest
from src.credit_card_validator import *

def test_validate_initial_digits():
    assert validate_initial_digits("3408002") == True
    assert validate_initial_digits("51059-3796") == False  # contains non-digit characters and not starting with "34" or "5"
    
def test_luhn_validation():
    assert luhn_validation("4012888888881") == True  # known valid number without initial digit validation
    assert luhn_validation("4012-8888-8888-1") == False  # contains non-digit characters and not starting with "34" or "5"
    
def test_validate_credit_card_number():
    assert validate_credit_card_number("401288888888019") == True  # known valid number without initial digit validation and proper length
    assert validate_credit_card_number("3782822463571") == False  # missing last check digit, should fail Luhn test with correct digits but not pass due to starting "3" instead of "4" or higher.
    assert validate_credit_card_number("5105990000002") == True  # valid VISA number without initial check digit, should succeed all checks because it's a standard length and prefix for Visa cards starting with "4" or higher.
    assert validate_credit_card_number("3782822-166550") == False  # missing last two digits of the card number, should fail Luhn test regardless due to incomplete input string length and non-digit characters present in between valid prefixes for 'Amex' cards.
    assert validate_credit_card_number("49786310085") == False  # not a standard Visa or Amex card number format as it does not start with "34", "35" nor has the correct check digit for validity based on Luhn algorithm.
