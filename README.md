# Study Tracker 📚

A small Python study-session tracker built by **Anjan Halder** as part of his journey to become an AI Engineer.

Log what you studied and for how long, then see your sessions and total study time. Everything is saved permanently in `sessions.json`, so your record survives restarts.

## What it does
- Add a study session (topic + minutes) — today's date is added automatically
- List all past sessions
- Show total study minutes
- Handles bad input gracefully (typing text instead of a number won't crash it)
- Safe file loading: a missing or corrupted `sessions.json` won't crash the app

## Concepts used
- OOP: a `StudyTracker` class with `__init__`, `self`, and methods
- JSON file reading/writing (`json.load` / `json.dump`)
- Error handling with `try/except` (`ValueError`, `FileNotFoundError`, `json.JSONDecodeError`)
- `datetime.date`, list/dict data modeling, generator expressions with `sum()`
- Menu loop with `while True` and `if __name__ == "__main__"`

## Run it
```bash
python main.py
```

Then choose from the menu: `1` add session, `2` show sessions, `3` total time, `4` exit.
