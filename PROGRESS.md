# Progress

## Current stage
Stage 1: counting-based next-character model. Tasks 1-4 done (counts, probabilities, sampling, loss). Remaining: comment + commit loss(), the Stage 1 quiz, the README. Curriculum stage 8 (papers) removed by choice on 2026-12-27; the total is now about 65-90 hours.

## What I've built
- Repo set up: CLAUDE.md, PROGRESS.md, .gitignore, .claude/settings.json, git initialized, .venv created.
- counts.py: reads input.txt (Tiny Shakespeare, 1,115,394 chars, 65 unique) and counts single characters and adjacent pairs.
  - subsequent_char(c): the top 5 followers of c.
  - probs_after(c): a dict {next_char: P(next | c)}, which sums to 1.
  - generate(start, length): samples a chain with random.choices, weighted by probs_after.
  - loss(): average negative log-likelihood. Builds a dict of dicts {c: probs_after(c)} once, then loops over the unique pairs in doubleChars, adding count * log P(nxt | c), and divides by the summed counts. Result: 2.4525.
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
- Loss = average of -log P(the actual next char). The text is the answer key: the loss looks up the probability the model gave to what really came next. Confidence alone earns nothing.
- Why logs: products become sums (no underflow), log is increasing (so the ranking of models is kept), and -log P reads as surprise.
- Perfect model: loss 0. Uniform over 65: ln 65 ≈ 4.17. Bigram: 2.45.
- Perplexity = e^loss ≈ 11.6: as uncertain as a uniform choice among ~11.6 characters.
- Repeating a term n times: add n * log p, not log(p * n). Caught when I put the count inside math.log.
- Chained dict indexing: d[c][nxt].
- dict.keys() returns a view that can't be indexed. Wrap it in list(). I read the traceback's last line to find this.

## Concepts still shaky
- Counting distinct keys vs summing counts: my first denominator added 1 per pair type, not the pair's count. Caught by tracing a small example.
- I forget return statements (twice: probs_after and generate).
- Log bases: I used log10 for log(65) (got 1.8) when math.log is natural log. The base has to match the loss's base.
- I skipped the predictions before running loss() and needed prompting. Do the predictions first.
- First loss draft overwrote the total (= instead of +=). Same family as the forgotten returns: check what accumulates.
- I needed the toy example (text "aab") to see what the per-character distribution was for. Worth asking again in the quiz.
- I got the countPairs number conceptually (sum of pair counts) but didn't state the exact value (N-1 = 1,115,393).
- Commit messages: I wrote "Bigram model finished" (a status). Aim for what the code does.
- Earlier: off-by-one in loop bounds, and reusing a variable name for a different type.

## Next task
1. Add comments to loss(), check that countPairs prints N-1, and commit (git status/diff first; the message says what the code does).
2. Stage 1 quiz: 4-5 questions covering counting vs summing, why sampling beats greedy, why logs, what the loss measures, and perplexity. One should be a break-it: what happens to the loss if a pair in the evaluation text never appeared in the counts (P = 0)? Prediction pending.
3. Shape the README with me (what the repo is, Stage 1 results: loss 2.45 vs uniform 4.17, a sample of the generated text).
4. Then Stage 2: a tiny neural network with hand-written backprop.
