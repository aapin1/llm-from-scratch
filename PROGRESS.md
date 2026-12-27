# Progress

## Current stage
Stage 1: counting-based next-character model. Tasks 1-3 done (counts, probabilities, sampling). Task 4 (loss) explained, not yet written. Curriculum stage 8 (papers) removed by choice on 2026-12-27; the total is now about 65-90 hours.

## What I've built
- Repo set up: CLAUDE.md, PROGRESS.md, .gitignore, .claude/settings.json, git initialized, .venv created.
- counts.py: reads input.txt (Tiny Shakespeare, 1,115,394 chars, 65 unique) and counts single characters and adjacent pairs.
  - subsequent_char(c): the top 5 followers of c.
  - probs_after(c): a dict {next_char: P(next | c)}, which sums to 1.
  - generate(start, length): samples a chain with random.choices, weighted by probs_after.
- Commits: 814498a (counts), 89a6fad (probabilities), 80fd39c (generator).

## Concepts I've got
- Adjacent pairs overlap: N characters give N-1 pairs.
- P(next | c) = count(c, next) / sum of the counts of pairs starting with c. It sums to 1.
- The denominator must be the sum of the pair counts, not singleChars[c]: the last character of the file ('\n') starts no pair.
- It's a bigram model: one character of memory, so the output gets local pairs, spacing and capitals right but has no real words.
- Greedy decoding (always taking the top choice) with one-character memory falls into a loop. Sampling avoids that.
- Break-it experiment: uniform weights look less like English and produce fewer spaces, while 'q' still gives 'u'. The weights carry the knowledge, not the set of options.
- Underflow: a product of about 1.1M probabilities of about 0.1 is 10^-1,100,000, which a float stores as 0.0.
- '\n' is a single newline character, and capitals usually follow it (speaker names).
- dict.keys() returns a view that can't be indexed. Wrap it in list(). I read the traceback's last line to find this.

## Concepts still shaky
- Counting distinct keys vs summing counts: my first denominator added 1 per pair type, not the pair's count. Caught by tracing a small example.
- I forget return statements (twice: probs_after and generate).
- Logs are new to me: log(a*b) = log a + log b was just introduced. Check that I can explain why we negate and average.
- Commit messages: I wrote "Bigram model finished" (a status). Aim for what the code does.
- Earlier: off-by-one in loop bounds, and reusing a variable name for a different type.

## Next task
Stage 1, Task 4: write loss(), the average negative log-likelihood over all adjacent pairs, using math.log.
- Performance hint already given: precompute each character's distribution once (don't call probs_after 1.1M times).
- Predictions still pending: the loss of a perfect model, the loss of a uniform guess over 65 chars, and where the bigram lands between them.
- Then the Stage 1 quiz (4-5 questions), a commit, and a README for the repo.
