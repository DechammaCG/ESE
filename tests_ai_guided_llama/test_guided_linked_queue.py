import pytest
from src.linked_queue import LinkedQueue

def test_queue_operations():
    q = LinkedQueue()
    assert q.is_empty() is True
    q.put(1)
    q.put(2)
    assert len(q) == 2
    assert q.get() == 1
    assert q.get() == 2
    assert q.is_empty() is True

def test_queue_empty_error():
    q = LinkedQueue()
    with pytest.raises(IndexError):
        q.get()