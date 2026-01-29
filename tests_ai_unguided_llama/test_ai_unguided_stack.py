from src.stack import *

import pytest

def test_stack_init():
    stack = Stack(5)
    assert stack.limit == 5
    assert len(stack.stack) == 0

def test_stack_push():
    stack = Stack(10)
    for i in range(10):
        stack.push(i)
    assert stack.size() == 10

def test_stack_pop():
    stack = Stack(10)
    for i in range(10):
        stack.push(i)
    assert stack.pop() == 9
    assert stack.pop() == 8
    assert stack.pop() == 7
    with pytest.raises(StackUnderflowError):
        stack.pop()

def test_stack_peek():
    stack = Stack(10)
    for i in range(10):
        stack.push(i)
    assert stack.peek() == 0

def test_stack_is_empty():
    stack = Stack(10)
    assert stack.is_empty() is True
    stack.push(1)
    assert stack.is_empty() is False

def test_stack_is_full():
    stack = Stack(5)
    for i in range(6):
        stack.push(i)
    assert stack.is_full() is True

def test_stack_size():
    stack = Stack(10)
    assert stack.size() == 0
    for i in range(10):
        stack.push(i)
    assert stack.size() == 10

def test_stack_contains():
    stack = Stack([1, 2, 3])
    assert 2 in stack
    assert 4 not in stack

def test_stack_to_str():
    stack = Stack([1, 2, 3])
    assert str(stack) == "[1, 2, 3]"

def test_stack_bool():
    stack = Stack()
    assert bool(stack) is False
    stack.push(1)
    assert bool(stack) is True

def test_stack_underflow_error():
    with pytest.raises(StackUnderflowError):
        Stack(5).pop()

def test_stack_overflow_error():
    with pytest.raises(StackOverflowError):
        Stack(5).push(10)

def test_empty_stack():
    stack = Stack()
    with pytest.raises(StackUnderflowError):
        stack.pop()

def test_empty_string():
    assert str(Stack()) == "[]"