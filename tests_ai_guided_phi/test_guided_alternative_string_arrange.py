import pytest
from src.alternative_string_arrange import alternative_string_arrange

def test_arrange_extra_left():
    assert alternative_string_arrange("ABCD", "XY") == 'AXBYCD'

def test_arrange_extra_right():
    assert alternative_string_arrange("XY", "ABCD") == 'XAYBCD'

def test_arrange_empty_second():
    assert alternative_string_arrange("ABC", "") == 'ABC'