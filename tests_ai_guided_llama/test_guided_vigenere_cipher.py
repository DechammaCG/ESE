import pytest
from src.vigenere_cipher import encrypt_message, decrypt_message

def test_vigenere_encryption():
    key, msg = 'HDarji', 'This is Harshil Darji from Dharmaj.'
    expected = 'Akij ra Odrjqqs Gaisq muod Mphumrs.'
    assert encrypt_message(key, msg) == expected

def test_vigenere_decryption():
    key, encrypted = 'HDarji', 'Akij ra Odrjqqs Gaisq muod Mphumrs.'
    expected = 'This is Harshil Darji from Dharmaj.'
    assert decrypt_message(key, encrypted) == expected