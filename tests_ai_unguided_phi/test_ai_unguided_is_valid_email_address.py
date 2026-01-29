
import pytest
from src.is_valid_email_address import *

# Fixture for common email structures to use in tests without repeating the setup code
@pytest.fixture
def common_emails():
    return [
        ("simple@example.com", True),
        ("very.common@example.com", True),
        ("disposable.style.email.with+symbol@example.com", True),
        ("other-email-with-hyphen-at-and.-subdomains.example.com", True),
        ("fully-qualified-domain@example.com", True),
        ("user.name+tag+sorting@example.com", True),
        ("x@example.com", True),
        ("example-indeed@strange-example.com", True),
    ]

def test_is_valid_email_address(common_emails):
    for email, expected in common_emails:
        assert is_valid_email_address(email) == expected, f"{email} validation failed."
    
# Testing edge cases and error handling
def test_invalid_at_symbol():
    with pytest.raises(ValueError):
        _ = is_valid_email_address("@example.com")
        
def test_too_long_local_part():
    long_local_part = "a" * (MAX_LOCAL_PART_OCTETS + 1)
    assert not is_valid_email_address(f"{long_local_part}@example.com")
    
def test_too_many_dots_in_local_part():
    with pytest.raises(ValueError):
        _ = is_valid_email_address("a..b@example.com")
        
def test_only_periods_or_underscores_in_local_part():
    local_parts = [".", "_"] * MAX_LOCAL_PART_OCTETS + [".", "."]  # Two consecutive dots or underscores in a row
    for i in range(MAX_LOCAL_PART_OCTETS):
        with pytest.raises(ValueError):
            _ = is_valid_email_address("a" * (i + 1) + local_parts[0] + "b@example.com")
        
def test_invalid_characters_in_local_part():
    with pytest.raises(ValueError):
        _ = is_valid_email_address("john's+mailbox@" + get_random_domain())  # Assuming 'get_random_domain()' generates valid domain parts for testing purposes
        
def test_invalid_characters_in_domain():
    with pytest.raises(ValueError):
        _ = is_valid_email_address("john@example[com")
        
def test_leading_or_trailing_hyphens_and_dots():
    invalid_starting_characters = ["-", "."] * (MAX_LOCAL_PART_OCTETS - 1) + [".", "."] * (MAX_DOMAIN_OCTETS - MAX_LOCAL_PART_OCTETS)
    for i in range(len(invalid_starting_characters)):
        with pytest.raises(ValueError):
            _ = is_valid_email_address("a" * (i + 1) + invalid_startingin