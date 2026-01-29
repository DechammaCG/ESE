def count_vowels(s: str) -> int:
    """
    Count the number of vowels in a given string.

    """
    if not isinstance(s, str):
        raise ValueError("Input must be a string")

    vowels = "aeiouAEIOU"
    return sum(1 for char in s if char in vowels)


