from src.is_palindrome import ListNode, is_palindrome, is_palindrome_dict

def test_is_palindrome_linked_list():
    # 1 -> 2 -> 1
    head = ListNode(1, ListNode(2, ListNode(1)))
    assert is_palindrome(head) is True
    
    # 1 -> 2
    head2 = ListNode(1, ListNode(2))
    assert is_palindrome(head2) is False

def test_is_palindrome_dict():
    head = ListNode(1, ListNode(2, ListNode(2, ListNode(1))))
    assert is_palindrome_dict(head) is True