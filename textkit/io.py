"""File helpers."""


def read_text(path: str) -> str:
    """Return the exact text of the file at ``path`` (UTF-8, no newline translation).

    Raises FileNotFoundError if the file does not exist.
    """
    with open(path, encoding="utf-8", newline="") as f:
        return f.read()
