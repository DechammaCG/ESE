import pytest
from src.is_valid_email_address import is_valid_email_address

def test_valid_emails():
    assert is_valid_email_address("simple@example.com") is True
    assert is_valid_email_address("user.name+tag@example.com") is True
    assert is_valid_email_address("x@example.com") is True

def test_invalid_symbol_count():
    # Rule (1): Must have exactly one @
    assert is_valid_email_address("abc.example.com") is False
    assert is_valid_email_address("a@b@c@example.com") is False

def test_invalid_local_and_domain_chars():
    # Rules (3) and (5): Character validation
    assert is_valid_email_address("a(c)d@example.com") is False
    assert is_valid_email_address("test@exa#mple.com") is False

def test_dot_placement_rules():
    # Rules (4) and (7): Dots cannot start/end or be consecutive
    assert is_valid_email_address(".abc@example.com") is False
    assert is_valid_email_address("abc.@example.com") is False
    assert is_valid_email_address("abc..def@example.com") is False
    assert is_valid_email_address("abc@example..com") is False

def test_length_constraints():
    # Rule (2): Length octets
    long_local = "a" * 65 + "@example.com"
    assert is_valid_email_address(long_local) is False