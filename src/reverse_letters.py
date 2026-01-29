def reverse_letters(sentence: str, length: int = 0) -> str:
    """
    Reverse all words that are longer than the given length of characters in a sentence.
    If unspecified, length is taken as 0

    """
    return " ".join(
        "".join(word[::-1]) if len(word) > length else word for word in sentence.split()
    )

if __name__ == "__main__":
    print(reverse_letters("Hey wollef sroirraw"))

