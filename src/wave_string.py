def wave(txt: str) -> list:
    """
    Returns a so called 'wave' of a given string
   
    """

    return [
        txt[:a] + txt[a].upper() + txt[a + 1 :]
        for a in range(len(txt))
        if txt[a].isalpha()
    ]



