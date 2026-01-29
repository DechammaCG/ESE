def remove_duplicates(sentence: str) -> str:
    """
    Remove duplicates from sentence
  
    """
    return " ".join(sorted(set(sentence.split())))



