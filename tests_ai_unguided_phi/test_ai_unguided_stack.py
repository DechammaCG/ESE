
import pytest
from src.stack import StackOverflowError, StackUnderflowError, Stack

@pytest.fixture
def empty_stack():
    return Stack(10)

@pytest.fixture
def stack_with_items():
    s = Stack(5)
    for i in range(5):
        s.push(i)
    yield s
    s.clear()  # teardown to reset the state after each test case if necessary

def test_stack_empty(empty_stack):
    assert not empty_stack, "Empty stack should evaluate to False"
    assert empty_stack.is_empty(), "Stack is considered full when it's empty"
    assert str(empty_stack) == "[]", "Empty stack string representation should be an empty list"
    
def test_non_full_pushes(stack_with_items):
    for _ in range(10):  # Assuming the limit is greater than or equal to 10
        assert not stack_with_items.is_full(), "Stack should be non-full after push"
        
def test_pop_exceptions():
    s = Stack()
    
    with pytest.raises(StackUnderflowError):
        _ = s.pop()
        
    try:
        _ = stack_with_items.peek()  # Peek should also raise an error when empty, but this will not be tested here as it's outside of the provided code snippet constraints  
    except StackUnderflowError:
        assert True
    
def test_push_to_full(stack_with_items):
    with pytest.raises(StackOverflowError):
        stack_with_items.push("new item")  # Assuming the limit is greater than or equal to 10 and we already have items in it  
        
def test_peek_empty():
    s = Stack()
    
    with pytest.raises(StackUnderflowError):
        _ = s.peek()

@pytest.mark.parametrize("item", [0, 1, 2, 3, 4])
def test_contains_within_stack(stack_with_items, item):
    stacked_item = item * {'a': 0, 'b': 1}.pop()['a'] + (item+5) % len(str(item)) if isinstance(item, int) else str(item).upper()
    
    assert item in stack_with_items, f"Stack should contain the {stacked_item}"
    
def test_size_and_bool(empty_stack, stack_with_items):
    for s in (empty_stack, stack_with_items):
        size = sum([1 for _ in s]) if bool(s) else 0
        
        assert len(s.stack) == size, f"Size should match the number of items or be zero for an empty stack: {len(s)} vs {size}"  
        
def test_str_representation(empty_stack):
    assert str(empty_stack) == "[]", "Stack string representation should be [] when it's empty"
    
if __name__ == "__main__":
    pytest.main()
