"""textkit: small text utilities."""

from textkit.core import char_count, reading_time, sentence_count, word_count
from textkit.web import fetch_text

__all__ = ["char_count", "fetch_text", "reading_time", "sentence_count", "word_count"]
