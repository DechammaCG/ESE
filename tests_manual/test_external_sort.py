import pytest
from src.external_sort import parse_memory

def test_parse_memory_kilobytes():
    assert parse_memory("10k") == 10240

def test_parse_memory_megabytes():
    assert parse_memory("1m") == 1048576

def test_parse_memory_bytes():
    assert parse_memory("512") == 512