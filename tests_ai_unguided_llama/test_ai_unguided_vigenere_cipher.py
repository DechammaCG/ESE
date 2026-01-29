from src.vigenere_cipher import *

def test_main():
    message = "Hello"
    key = "KEY"
    mode = "e"

    main(message, key, mode)

def test_encrypt_message():
    message = "ABCDEF"
    key = "KEY"

    assert translate_message(key, message, "encrypt") == "EBCFEE"

def test_decrypt_message():
    message = "EBCFEE"
    key = "KEY"

    assert translate_message(key, message, "decrypt") == "ABCDEF"

def test_translated_message_uppercase():
    message = "ABCD"
    key = "KEY"

    assert translate_message(key, message, "encrypt").isupper()

def test_translated_message_lowercase():
    message = "abcd"
    key = "KEY"

    assert translate_message(key, message, "decrypt").islower()

def test_key_index_cycle():
    message = "ABCDEFGH"
    key = "KEY" * 3

    translated = translate_message(key, message, "encrypt")

    assert len(translated) == len(message)

def test_untranslated_symbol():
    message = "AaBc!"
    key = "KEY"

    result = translate_message(key, message, "encrypt")

    assert result.count('A') + result.count('a') + result.count('B') + result.count('b') + \
          result.count('C') + result.count('c') == len(message)

def test_input_length():
    message = 5
    key = "KEY"

    with pytest.raises(TypeError):
        translate_message(key, message, "encrypt")

def test_key_length():
    message = "ABCDEF"
    key = []

    with pytest.raises(ValueError):
        translate_message(key, message, "encrypt")

def test_empty_message():
    message = ""
    key = "KEY"

    assert translate_message(key, message, "encrypt") == ""

def test_empty_key():
    message = "ABCDEF"
    key = None

    with pytest.raises(TypeError):
        translate_message(key, message, "encrypt")