"""Core text utilities."""


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in ``text``."""
    return len(text.split())


def char_count(text: str, include_spaces: bool = True) -> int:
    """Return the number of characters in ``text``, optionally ignoring whitespace."""
    if include_spaces:
        return len(text)
    return sum(1 for ch in text if not ch.isspace())
