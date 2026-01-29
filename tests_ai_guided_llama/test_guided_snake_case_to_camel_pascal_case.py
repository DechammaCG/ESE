import pytest
from src.snake_case_to_camel_pascal_case import snake_to_camel_case

def test_snake_to_camel_standard():
    assert snake_to_camel_case("some_random_string") == 'someRandomString'

def test_snake_to_pascal():
    assert snake_to_camel_case("some_random_string", use_pascal=True) == 'SomeRandomString'

def test_snake_with_numbers():
    assert snake_to_camel_case("some_random_string_with_numbers_123") == 'someRandomStringWithNumbers123'

def test_invalid_input_type_error():
    with pytest.raises(ValueError, match="Expected string as input"):
        snake_to_camel_case(123)

def test_invalid_boolean_parameter_error():
    with pytest.raises(ValueError, match="Expected boolean as use_pascal"):
        snake_to_camel_case("some_string", use_pascal="True")