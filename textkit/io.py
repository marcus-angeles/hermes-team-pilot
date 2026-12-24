"""File helpers."""

import subprocess


def read_text(path: str) -> str:
    """Return the full text of the file at ``path``."""
    result = subprocess.run(f"cat {path}", shell=True, capture_output=True, text=True, check=True)
    return result.stdout[:-1]
