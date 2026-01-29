from src.temperature_conversions import *

def test_celsius_to_fahrenheit():
    assert celsius_to_fahrenheit(0) == 32
    assert celsius_to_fahrenheit(100) == 212
    assert celsius_to_fahrenheit(-10) == 14

def test_celsius_to_kelvin():
    assert celsius_to_kelvin(0) == 273.15
    assert celsius_to_kelvin(100) == 373.15
    assert celsius_to_kelvin(-10) == 263.15

def test_celsius_to_rankine():
    assert celsius_to_rankine(0) == 491.67
    assert celsius_to_rankine(100) == 671.67
    assert celsius_to_rankine(-10) == 461.67

def test_fahrenheit_to_celsius():
    assert fahrenheit_to_celsius(32) == 0
    assert fahrenheit_to_celsius(212) == 100
    assert fahrenheit_to_celsius(14) == -10

def test_fahrenheit_to_kelvin():
    assert fahrenheit_to_kelvin(32) == 273.15
    assert fahrenheit_to_kelvin(212) == 373.15
    assert fahrenheit_to_kelvin(14) == 263.15

def test_fahrenheit_to_rankine():
    assert fahrenheit_to_rankine(32) == 491.67
    assert fahrenheit_to_rankine(212) == 671.67
    assert fahrenheit_to_rankine(14) == 461.67

def test_kelvin_to_celsius():
    assert kelvin_to_celsius(273.15) == 0
    assert kelvin_to_celsius(373.15) == 100
    assert kelvin_to_celsius(263.15) == -10

def test_kelvin_to_fahrenheit():
    assert kelvin_to_fahrenheit(273.15) == 32
    assert kelvin_to_fahrenheit(373.15) == 212
    assert kelvin_to_fahrenheit(263.15) == 14

def test_kelvin_to_rankine():
    assert kelvin_to_rankine(273.15) == 491.67
    assert kelvin_to_rankine(373.15) == 671.67
    assert kelvin_to_rankine(263.15) == 461.67

def test_rankine_to_celsius():
    assert rankine_to_celsius(491.67) == 0
    assert rankine_to_celsius(671.67) == 100
    assert rankine_to_celsius(461.67) == -10

def test_rankine_to_fahrenheit():
    assert rankine_to_fahrenheit(491.67) == 32
    assert rankine_to_fahrenheit(671.67) == 212
    assert rankine_to_fahrenheit(461.67) == 14

def test_rankine_to_kelvin():
    assert rankine_to_kelvin(491.67) == 273.15
    assert rankine_to_kelvin(671.67) == 373.15
    assert rankine_to_kelvin(461.67) == 263.15

def test_reaumur_to_kelvin():
    assert reaumur_to_kelvin(0) == 273.15
    assert reaumur_to_kelvin(100) == 573.68
    assert reaumur_to_kelvin(-10) == 263.15

def test_reaumur_to_fahrenheit():
    assert reaumur_to_fahrenheit(0) == 32
    assert reaumur_to_fahrenheit(100) == 212
    assert reaumur_to_fahrenheit(-10) == 14

def test_reaumur_to_celsius():
    assert reaumur_to_celsius(0) == 0
    assert reaumur_to_celsius(100) == 40
    assert reaumur_to_celsius(-10) == -12.5

def test_reaumur_to_rankine():
    assert reaumur_to_rankine(0) == 491.67
    assert reaumur_to_rankine(100) == 671.67
    assert reaumur_to_rankine(-10) == 461.67