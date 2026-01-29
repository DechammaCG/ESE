import pytest
from src.temperature_conversions import (
    celsius_to_fahrenheit, 
    celsius_to_kelvin,
    reaumur_to_celsius
)

def test_celsius_conversions():
    assert celsius_to_fahrenheit(0) == 32.0
    assert celsius_to_kelvin(0) == 273.15

def test_reaumur_conversions():
    assert reaumur_to_celsius(40) == 50.0
    assert reaumur_to_celsius(0) == 0.0

def test_conversion_errors():
    with pytest.raises(ValueError):
        celsius_to_fahrenheit("not a number")