from src.snake_case_to_camel_pascal_case import *

def test_snake_to_camel_case_with_pascal():
    assert snake_to_camel_case('hello_world', True) == 'HelloWorld'

def test_snake_to_camel_case_without_pascal():
    assert snake_to_camel_case('hello_world') == 'HelloWorld'

def test_snake_to_camel_case_empty_string():
    assert snake_to_camel_case('') == ''

def test_snake_to_camel_case_single_word():
    assert snake_to_camel_case('hello') == 'hello'

def test_snake_to_camel_case_with_pascal_and_single_word():
    assert snake_to_camel_case('hello', True) == 'Hello'

def test_snake_to_camel_case_invalid_input_type():
    with pytest.raises(ValueError):
        snake_to_camel_case(123, False)

def test_snake_to_camel_case_invalid_use_pascal_type():
    with pytest.raises(ValueError):
        snake_to_camel_case('hello_world', 123)