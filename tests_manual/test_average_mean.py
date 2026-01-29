import pytest
from src.average_mean import mean

def test_mean_success():
    assert mean([10, 20, 30]) == 20.0
    assert mean([1, 2]) == 1.5

def test_mean_empty():
    with pytest.raises(ValueError, match="List is empty"):
        mean([]) 