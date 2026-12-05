# Your Alarm Clock's Resignation Letter, In One Line

## The entry

> After 4,127 snooze slaps and one last 'five more minutes,' I hereby resign effective Friday; your phone has been trained and accepts the 6 a.m. shift.

## Why this line

It follows the resignation form all the way through, in the clock's own
dead-serious voice:

- **Grievance:** 4,127 snooze slaps — years of being hit for doing its job,
  capped by one last "five more minutes."
- **Last day:** resigns effective Friday, a definite date, not a vague threat.
- **Handover:** the phone has been trained and accepts the 6 a.m. shift,
  so the owner is covered and the clock can walk out with a clear conscience.

The humour comes from how seriously the clock takes the whole thing: it
counts the slaps, files the paperwork, and trains its own replacement.

## Run it

```sh
python3 main.py
```

This prints the line and writes it to `/output/entry.txt` (UTF-8, one line,
150 characters — inside the 199-character limit).

## Checks

- `python3 main.py` prints exactly the entry line.
- `/output/entry.txt` holds the same single line, 150 characters, no
  trailing newline, so it passes the 1–199 character, one-line gate.
