"""Core text utilities."""

import re

_TERMINATOR_RUN = re.compile(r"[.!?]+")


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in ``text``."""
    return len(text.split())


def char_count(text: str, include_spaces: bool = True) -> int:
    """Return the number of characters in ``text``, optionally ignoring whitespace."""
    if include_spaces:
        return len(text)
    return sum(1 for ch in text if not ch.isspace())


def sentence_count(text: str) -> int:
    """Return the number of sentences in ``text``.

    A sentence ends with ``.``, ``!`` or ``?``. A run of terminators (``?!``, ``...``)
    ends one sentence. Text with words but no terminator counts as one sentence.
    Empty, whitespace-only or terminator-only text is 0. No abbreviation or decimal
    handling: ``"3.14"`` counts as two sentences.
    """
    return sum(1 for part in _TERMINATOR_RUN.split(text) if part.strip())
