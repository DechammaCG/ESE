from src.is_palindrome import *

def test_is_palindrome():
    # Test case for an empty linked list
    assert is_palindrome(None) == True

    # Test case for a single node linked list
    node = ListNode()
    node.val = 1
    assert is_palindrome(node) == True

    # Test case for a two node linked list
    node2 = ListNode()
    node.next_node = ListNode()
    node.next_node.val = 2
    node.next_node.next_node = None
    assert is_palindrome(node) == False

    # Test case for a palindrome linked list
    node3 = ListNode()
    node3.val = 1
    node3.next_node = ListNode()
    node3.next_node.val = 2
    node3.next_node.next_node = ListNode()
    node3.next_node.next_node.val = 2
    assert is_palindrome(node3) == True

    # Test case for a non-palindrome linked list
    node4 = ListNode()
    node4.val = 1
    node4.next_node = ListNode()
    node4.next_node.val = 2
    node4.next_node.next_node = ListNode()
    node4.next_node.next_node.val = 3
    assert is_palindrome(node4) == False

def test_is_palindrome_stack():
    # Test case for an empty linked list
    assert is_palindrome_stack(None) == True

    # Test case for a single node linked list
    node = ListNode()
    node.val = 1
    assert is_palindrome_stack(node) == True

    # Test case for a two node linked list
    node2 = ListNode()
    node.next_node = ListNode()
    node.next_node.val = 2
    node.next_node.next_node = None
    assert is_palindrome_stack(node) == False

    # Test case for a palindrome linked list
    node3 = ListNode()
    node3.val = 1
    node3.next_node = ListNode()
    node3.next_node.val = 2
    node3.next_node.next_node = ListNode()
    node3.next_node.next_node.val = 2
    assert is_palindrome_stack(node) == False

def test_is_palindrome_dict():
    # Test case for an empty linked list
    assert is_palindrome_dict(None) == True

    # Test case for a single node linked list
    node = ListNode()
    node.val = 1
    assert is_palindrome_dict(node) == True

    # Test case for a two node linked list
    node2 = ListNode()
    node.next_node = ListNode()
    node.next_node.val = 2
    node.next_node.next_node = None
    assert is_palindrome_dict(node) == False

