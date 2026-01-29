import pytest
from src.wave_string import wave

def test_wave_cat():
    assert wave('cat') == ['Cat', 'cAt', 'caT']

def test_wave_one():
    assert wave('one') == ['One', 'oNe', 'onE']

def test_wave_book():
    assert wave('book') == ['Book', 'bOok', 'boOk', 'booK']