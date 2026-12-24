# Contributing

Trunk-based: short-lived branches off `main`, small PRs, CI must be green.

## Checks (exactly what CI runs)

Windows (Git Bash):

```bash
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements-dev.txt
.venv/Scripts/python -m ruff check .
.venv/Scripts/python -m unittest discover -s tests -v
```

Linux/macOS: use `.venv/bin/python` instead of `.venv/Scripts/python`.

## PR body

```
Ticket: <kanban ticket id or 'none'>
Triggers: security=yes/no; data-gov=yes/no; creative=yes/no — <reason>
Data impact: none
Tests: <what you ran>
```
