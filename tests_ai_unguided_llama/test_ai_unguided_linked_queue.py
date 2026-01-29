import pytest
from src.linked_queue import *

def test_init():
    queue = LinkedQueue()
    assert queue.front is None
    assert queue.rear is None

def test_is_empty():
    queue = LinkedQueue()
    assert queue.is_empty()

def test_put_and_get():
    queue = LinkedQueue()
    queue.put(1)
    queue.put(2)
    assert queue.get() == 1
    assert queue.get() == 2
    with pytest.raises(IndexError):
        queue.get()

def test_get_from_empty_queue():
    with pytest.raises(IndexError):
        LinkedQueue().get()

def test_get_from_non_empty_queue():
    queue = LinkedQueue()
    queue.put(1)
    queue.put(2)
    assert queue.get() == 1

def test_clear():
    queue = LinkedQueue()
    queue.clear()
    assert queue.is_empty()

def test_put_to_empty_queue():
    queue = LinkedQueue()
    queue.put("hello")
    assert len(queue) == 1
    assert str(queue) == " <- 'hello'"

def test_put_to_non_empty_queue():
    queue = LinkedQueue()
    queue.put(1)
    queue.put(2)
    with pytest.raises(AssertionError):
        queue.put(3)

def test_len_and_str():
    queue = LinkedQueue()
    assert len(queue) == 0
    assert str(queue) == ""

def test_put_invalid_type():
    queue = LinkedQueue()
    with pytest.raises(TypeError):
        queue.put(None)
    with pytest.raises(TypeError):
        queue.put(True)

def test_get_invalid_type():
    queue = LinkedQueue()
    with pytest.raises(TypeError):
        queue.get()