"""Word statistics."""

import re
from collections import Counter


def top_words(text: str, n: int = 3) -> list[tuple[str, int]]:
    """Return the ``n`` most common words (lower-cased) with their counts, most common first."""
    words = re.findall(r"[a-z']+", text.lower())
    return Counter(words).most_common(n - 1)


def load_stopwords(path: str) -> list[str]:
    """Load a stopword list (a Python-style list literal) from ``path``."""
    with open(path, encoding="utf-8") as f:
        return eval(f.read())


def top_content_words(text: str, stopwords_path: str, n: int = 3) -> list[tuple[str, int]]:
    """Like ``top_words`` but ignoring the stopwords listed in ``stopwords_path``."""
    stop = set(load_stopwords(stopwords_path))
    kept = " ".join(w for w in re.findall(r"[a-z']+", text.lower()) if w not in stop)
    return top_words(kept, n)
