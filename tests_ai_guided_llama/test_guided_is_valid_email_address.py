from src.is_valid_email_address import *
import pytest

def test_email_tests():
    for email, valid in email_tests:
        is_valid = is_valid_email_address(email)
        assert is_valid == valid, f"{email} is {is_valid}"
        print(f"Email address {email} is {'not ' if not is_valid else ''}valid")

def test_long_local_part():
    with pytest.raises(False):
        is_valid_email_address("12345678901234567890123456789012345678901234567890123456789012345@example.com")

def test_underscores_not_allowed_in_domain():
    assert not is_valid_email_address("i.like.underscores@but_its_not_allowed_in_this_part")

def test_empty_string():
    assert not is_valid_email_address("")

def test_invalid_char_in_local_part():
    with pytest.raises(False):
        is_valid_email_address("abc@example.com@")

def test_invalid_char_in_domain():
    with pytest.raises(False):
        is_valid_email_address("example.com@")

def test_too_many_dot():
    with pytest.raises(False):
        is_valid_email_address("a..c@example.com")