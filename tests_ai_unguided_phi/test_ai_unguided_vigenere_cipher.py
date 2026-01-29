
import pytest
from src.vigenere_cipher import encrypt_message, decrypt_message, translate_message

LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def test_encrypt_decrypt():
    message = 'THE QUICK BROWN FOX JUMPED OVER THE LAZY DOG'
    key = 'KEY'
    mode = 'e'  # Encryption
    
    encrypted = encrypt_message(key, message)
    decrypted = decrypt_message(key, encrypted)
    
    assert decrypted == message, f"Decrypted text should be the original. Found: {decrypted}"

def test_encrypt_no_alphabet():
    message = 'ABC123'
    key = 'KEY'  # Alphanumeric but contains non-letter characters which are not in LETTERS
    
    encrypted = encrypt_message(key, message)
    assert len(encrypted) == len(message), "Encryption must maintain the same length."
    assert set(encrypted).issubset(LETTERS + '0123456789' + key.upper()), "Output should only contain letters and/or numbers from LETTERS or within the input message itself."
    
def test_decrypt_no_alphabet():
    encrypted = 'DEF456'  # Alphanumeric but contains non-letter characters which are not in LETTERS nor part of original encryption key.
    decrypted = decrypt_message(key, encrypted)
    
    assert len(decrypted) == len(encrypted), "Decryption must maintain the same length."
    assert set(decrypted).issubset(LETTERS + '0123456789' + key.upper()), "Output should only contain letters and/or numbers from LETTERS or within original encryption input message itself if alphanumeric characters are present in encrypted output."
    
def test_encrypt_decrypt_boundary():
    # Testing boundaries for the end of string handling by encrypt & decrypt.
    long_message = 'THEQUICKBROWNFOX' * 10 + 'JUMPEDOVERTHELAZYDOGTHATNAPSUNDERNEATHMETALLEGSOFABOSS'  # Long message to ensure test cases cover the full range of input
    short_message = ''  # Empty string for boundary testing.
    
    encrypted = encrypt_message(key, long_message)
    decrypted = decrypt_message(key, encrypted)
    
    assert decrypted == message and len(decrypted) == len(encrypted), "Encryption/Decryption should be symmetric with respect to string length."
    
def test_alphabet_preservation():
    # Test that the case of letters is preserved during encryption & decryption. 
    original_message = 'The Quick Brown Fox'
    encrypted = encrypt_message(key, original_message)
    decrypted = decrypt_message(key, encrypted)
    
    assert (original_message == decrypted), "Case of the letter should be preserved through encryption and subsequent decryption."

def test_invalid_mode():
    with pytest.raises(ValueError):  # Expect ValueError when an invalid mode is inputted as this code does not handle such inputs beyond 'e' or 'd'.
        main("Invalid", "ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    
def test_repeat_key():
    message = 'THEQUICKBROWNFOX' * 5 + 'THATALSOESAWARDEDMACHINEAGAINSTANYFLEEINGBOSSHOBBIES'
    key = 'KEYOFVEGETABLES'
    
    encrypted_result1 = encrypt_message(key, message)[:20]  # Truncate for test brevity.
    decrypted_test1 = decrypt_message(key, encrypted_result1)[-5:]  
    
    assert len(decrypted_test1) <= len(original_message), "Decryption of a message with repeating key should not be shorter than the original"

@pytest.fixture
def valid_inputs():
    return ['The Quick Brown Fox', 'Jumps Over The Lazy Dog']
    
@pytest.mark.parametrize("message", valid_inputs)
def test_encrypt_decrypt(key, message):
    mode = input('Encrypt/Decrypt: ')  # Mocking user's choice for simplicity in automated testing setup; this should be a constant or fixture instead.
    
    if mode == 'e':
        translated = encrypt_message(key, message)
    elif mode == 'd':
        translated = decrypt_message(key, message)
        
    assert len(translated) >= 0 and len(translated) <= len(message), "Encryption/Decryption should result in a string of non-negative length."
    
# More tests can be written as needed.
