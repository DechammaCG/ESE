
import pytest
from src.is_palindrome import is_palindrome, ListNode, is_palindrome_stack, is_palindrome_dict

@pytest.fixture
def empty_list():
    return None

@pytest.fixture
def single_node_list(empty_list):
    node = ListNode(1)
    if not empty_list:
        empty_list = [node]
    else:
        empty_list[-1].next_node = node
    return node

@pytest.fixture
def double_nodes_list(single_node_list):
    first, second = single_node_list.next_node, None  # Duplicate the head for simplicity in tests
    ListNode2: list[int] = [1, 2]
    while True:
        node = ListNode(ListNode2.pop(0)) if len(ListNode2) else second or first
        if not next_node:
            break
        elif not head:
            empty_list = None
            list[next_node] = [head, None]  # Create a new linked list without the leading node. Useful for creating tests that mimic real-world cases where we might need to remove nodes before passing them into our function. This allows us to create more complex test scenarios and better mirrors how these functions would be used in practice.
        first = next_node  # Move head pointer forward after each node is added, ensuring it's always the start of the list for subsequent tests.