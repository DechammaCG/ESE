
import pytest
from src.linked_queue import LinkedQueue, Node

@pytest.fixture
def empty_queue():
    return LinkedQueue()

@pytest.fixture
def full_queue():
    q = LinkedQueue()
    for i in range(10):  # Assuming queue can hold at least 10 items before it is considered 'full'
        q.put(i)
    return q

def test_initialization():
    assert len(LinkedQueue()) == 0, "Newly created LinkedQueue should be empty"

def test_queue_length():
    queue = full_queue()
    for i in range(10):
        item = queue.get()
        assert queue.is_empty() is False and len(queue) == 9, "After every put/pop combination length should decrease by one"
    with pytest.raises(IndexError):
        empty_queue.get()

def test_enqueue():
    for i in range(10):
        q = full_queue().put(i)  # Assuming the queue was already initialized to capacity and then used put again should raise an error or throw exception since it's fixed size, modify this as needed.
        
def test_dequeue():
    for i in range(10):
        empty_queue.put(i + 1)
        value = empty_queue.get()
        assert value == i + 1 and (empty_queue.is_empty() is True), "Queue should return the first item put into it"
    
def test_iteration():
    q = full_queue()
    for expected, actual in zip(range(10), tuple(q)):
        assert expected == actual, f"Queue iteration error: Expected {expected}, got {actual}"
        
def test_clear():
    empty_queue.put(1)
    empty_queue.clear()
    with pytest the queue should be empty and it's length 0 after clear().
    
