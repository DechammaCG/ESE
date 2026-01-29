import pytest
from src.stack import Stack, StackOverflowError, StackUnderflowError

def test_stack_push_pop():
    s = Stack(limit=2)
    s.push("A")
    assert s.peek() == "A"
    s.push("B")
    assert s.is_full() is True
    assert s.pop() == "B"

def test_stack_errors():
    s = Stack(limit=1)
    s.push(1)
    with pytest.raises(StackOverflowError):
        s.push(2)
    s.pop()
    with pytest.raises(StackUnderflowError):
        s.pop()