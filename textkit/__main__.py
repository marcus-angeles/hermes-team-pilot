"""Command line: ``python -m textkit FILE`` prints the number of words in FILE."""

import argparse
import sys

from textkit.core import word_count
from textkit.io import read_text


def main() -> None:
    parser = argparse.ArgumentParser(prog="python -m textkit", description="Count words in a file.")
    parser.add_argument("file", help="UTF-8 text file")
    path = parser.parse_args().file
    try:
        text = read_text(path)
    except FileNotFoundError:
        sys.exit(f'Cannot find the file "{path}".')
    except (OSError, UnicodeDecodeError):
        sys.exit(f'Could not read "{path}" as a UTF-8 text file.')
    # Windows editors may prefix a byte order mark, which is not a word.
    count = word_count(text.removeprefix("\ufeff"))
    print(f"{count} word" if count == 1 else f"{count} words")


if __name__ == "__main__":
    main()
