# hermes-team-pilot

A tiny text-utilities library used to pilot the Hermes agent team's delivery pipeline
(ticket → PR → QA/Security verdicts → DevOps merge). See `CONTRIBUTING.md` for the checks.

- `sentence_count(text)` — number of sentences; `.`, `!` or `?` end one (a run like `?!` or `...` counts once), unterminated text is one, blank text is 0.
