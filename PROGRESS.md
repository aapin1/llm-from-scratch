# Progress

## Current stage
Stage 1: counting-based next-character model. Task 1 done. Task 2 (counts to probabilities) assigned.

## What I've built
- Repo set up: CLAUDE.md, PROGRESS.md, .gitignore, .claude/settings.json, git initialized, .venv created.
- counts.py: reads input.txt (Tiny Shakespeare, 1,115,394 chars, 65 unique), counts single characters and adjacent pairs, returns the top 5 characters after a given one.

## Concepts I've got
- Adjacent pairs overlap, and an N-character text has N-1 of them (got this after working through "hello").
- Counting with a dict: the first occurrence should be 1, not 0 (fixed after a trace).
- sorted() returns a new list; key=lambda sorts by value.
- 'q' is always followed by 'u' (609 times): a zero-spread distribution.

## Concepts still shaky
- First guess for the number of pairs was N/2, from thinking of chopped chunks rather than a sliding window. Fixed, but worth rechecking.
- Off-by-one and loop bounds came up several times (range(len) vs range(len-1)).
- Reused variable names across types (dict -> list), which caused a crash.
- Hasn't yet compared the space result with the prediction (expected wide spread, mostly consonants).

## Next task
Stage 1, Task 2: turn pair counts into conditional probabilities P(next | current). Predict first: what the probabilities after one character sum to, and P('u' | 'q').
