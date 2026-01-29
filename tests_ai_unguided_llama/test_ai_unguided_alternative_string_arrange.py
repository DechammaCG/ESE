import pytest
from src.alternative_string_arrange import *

def test_alternative_string_arrange():
    assert alternative_string_arrange("AB", "XYZ") == "AXYZB"
    assert alternative_string_arrange("", "") == ""
    assert alternative_string_arrange("A", "") == "A"
    assert alternative_string_arrange("", "X") == "X"
    assert alternative_string_arrange("ABC", "XYZ") == "AZXYCB"
    assert alternative_string_arrange("ABCD", "XYZ") == "AXYZBDC"
    assert alternative_string_arrange("A", "B") == ""
    with pytest.raises(TypeError):
        alternative_string_arrange(None, "xyz")

def test_alternative_string_arrange_length():
    assert len(alternative_string_arrange("", "")) == 0
    assert len(alternative_string_arrange("A", "")) == 1
    assert len(alternative_string_arrange("", "X")) == 1
    assert len(alternative_string_arrange("ABCD", "XYZ")) == 6

def test_alternative_string_arrange_input_types():
    with pytest.raises(TypeError):
        alternative_string_arrange(123, "xyz")
    with pytest.raises(TypeError):
        alternative_string_arrange(None, "xyz")

def test_alternative_string_arrange_edge_cases():
    assert alternative_string_arrange("AA", "") == ""
    assert alternative_string_arrange("", "AA") == ""
    assert alternative_string_arrange("A", "A") == ""