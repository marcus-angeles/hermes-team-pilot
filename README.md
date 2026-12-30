# hermes-team-pilot

A tiny text-utilities library used to pilot the Hermes agent team's delivery pipeline
(ticket → PR → QA/Security verdicts → DevOps merge). See `CONTRIBUTING.md` for the checks.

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
