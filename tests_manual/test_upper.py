import pytest
from src.upper import upper

def test_upper_lowercase():
    assert upper("wow") == 'WOW'

def test_upper_mixed_case():
    assert upper("Hello") == 'HELLO'

def test_upper_already_upper():
    assert upper("WHAT") == 'WHAT'

def test_upper_with_symbols():
    assert upper("wh[]32") == 'WH[]32'