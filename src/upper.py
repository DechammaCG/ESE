def upper(word: str) -> str:
    """
    Convert an entire string to ASCII uppercase letters by looking for lowercase ASCII
    letters and subtracting 32 from their integer representation to get the uppercase
    letter.

    
    """
    return "".join(chr(ord(char) - 32) if "a" <= char <= "z" else char for char in word)



