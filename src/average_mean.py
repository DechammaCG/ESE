from __future__ import annotations


def mean(nums: list) -> float:
    """
    Find mean of a list of numbers.
    """
    if not nums:
        raise ValueError("List is empty")
    return sum(nums) / len(nums)

