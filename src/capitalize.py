def capitalize(sentence: str) -> str:
    """
    Capitalizes the first letter of a sentence or word.

    """
    if not sentence:
        return ""

    # Capitalize the first character if it's a lowercase letter
    # Concatenate the capitalized character with the rest of the string
    return sentence[0].upper() + sentence[1:]

