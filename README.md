# hermes-team-pilot

A tiny text-utilities library used to pilot the Hermes agent team's delivery pipeline
(ticket → PR → QA/Security verdicts → DevOps merge). See `CONTRIBUTING.md` for the checks.

## Count the words in pasted text

No command line or internet needed once you have the folder (on GitHub: **Code → Download ZIP**,
then unzip it).

1. Double-click `count-words.html`. It opens in your web browser.
2. Paste your text into the box.

The number of words shows under the box, for example `4 words` for `the quick  brown fox`. It
changes as you edit. Your text stays on your computer.

## Count the words in a file

From the repository folder (Python 3.10 or newer, nothing to install):

```bash
python -m textkit notes.txt
```

If `notes.txt` contains `the quick  brown fox`, this prints:

```
4 words
```

## Functions

- `sentence_count(text)` — number of sentences; `.`, `!` or `?` end one (a run like `?!` or `...` counts once), unterminated text is one, blank text is 0.
- `reading_time(text, wpm=200)` — whole minutes to read `text`, rounded up (0 for blank text, otherwise at least 1); `wpm` must be a positive integer or `ValueError` is raised.
- `fetch_text(url, timeout=10.0)` — download an `https://` page (at most 1 MiB, strict UTF-8); other URLs or larger responses raise `ValueError`.
