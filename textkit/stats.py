"""Word statistics."""

import ast
import re
from collections import Counter


def _tokenize(text: str) -> list[str]:
    """Lower-case ``text`` and split it into words matching ``[a-z']+``.

    Digits and non-ASCII letters are not word characters and act as separators.
    """
    return re.findall(r"[a-z']+", text.lower())


def top_words(text: str, n: int = 3) -> list[tuple[str, int]]:
    """Return the ``n`` most common words (lower-cased) with their counts, most common first.

    Returns an empty list when ``n <= 0``. Words are matched with ``[a-z']+``
    (see ``_tokenize``).
    """
    if n <= 0:
        return []
    return Counter(_tokenize(text)).most_common(n)


def load_stopwords(path: str) -> list[str]:
    """Load a stopword list (a Python list literal of strings) from ``path``.

    ``path`` must come from trusted configuration, never from user input.
    The file is parsed with ``ast.literal_eval``, so code in it is never run.
    Raises ``ValueError`` if the content is not a list of strings.
    """
    with open(path, encoding="utf-8") as f:
        content = f.read()
    try:
        value = ast.literal_eval(content.strip())
    except (ValueError, SyntaxError, TypeError, MemoryError, RecursionError) as exc:
        raise ValueError(f"invalid stopwords file {path!r}: {exc}") from exc
    if not isinstance(value, list) or not all(isinstance(w, str) for w in value):
        raise ValueError(f"stopwords file {path!r} must contain a list of strings")
    return value


def top_content_words(text: str, stopwords_path: str, n: int = 3) -> list[tuple[str, int]]:
    """Like ``top_words`` but ignoring the stopwords listed in ``stopwords_path``.

    ``stopwords_path`` must come from trusted configuration (see ``load_stopwords``).
    """
    stop = set(load_stopwords(stopwords_path))
    kept = " ".join(w for w in _tokenize(text) if w not in stop)
    return top_words(kept, n)
