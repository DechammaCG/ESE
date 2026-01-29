from src.is_valid_email_address import *

import pytest

def test_valid_emails():
    for email, expected_result in email_tests:
        assert is_valid_email_address(email) == expected_result

def test_invalid_emails():
    invalid_emails = (
        "Abc.example.com",
        "A@b@c@example.com",
        "abc@example..com",
        "a(c)d,e:f;g<h>i[j\\k]l@example.com",
        "",
        ("12345678901234567890123456789012345678901234567890123456789012345@example.com", False),
        ("i.like.underscores@but_its_not_allowed_in_this_part"),
    )
    for email, expected_result in invalid_emails:
        assert is_valid_email_address(email) == expected_result

def test_max_octets():
    max_local_part_octets = 64
    max_domain_octets = 255
    for local_part in ["".join(chr(i) for i in range(65)) for _ in range(max_local_part_octets + 1)]:
        assert len(local_part) <= max_local_part_octets

    for domain in ["".join(chr(i) for i in range(256)) for _ in range(max_domain_octets + 1)]:
        assert len(domain) <= max_domain_octets

def test_empty_email():
    assert is_valid_email_address("") == False

def test_quoted_local_part():
    quoted_local_part = '"simple@example.com"'
    with pytest.raises(ValueError):
        is_valid_email_address(quoted_local_part)

@pytest.fixture
def invalid_char() -> str:
    return "a(c)d,e:f;g<h>i[j\\k]l"

def test_invalid_chars(invalid_char: str):
    with pytest.raises(ValueError):
        is_valid_email_address(f"test@{invalid_char}.com")