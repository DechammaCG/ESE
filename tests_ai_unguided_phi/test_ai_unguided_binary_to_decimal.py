

import pytest

from src.binary_to_decimal import bin_to_decimal


def test_bin_to_decimal():
    assert bin_to_decimal('101') == 5
    assert bin_to_decimal('-101') == -5
    
    with pytest.raises(ValueError):
        bin_to_decimal('202')
        
    with pytest.raises(ValueError):
        bin_to_decimal('  101  ')
    
    with pytest.raises(ValueError):
        bin_to_decimal('-a1')
        
    with pytest.raises(ValueError):
        bin_to_decimal('')
