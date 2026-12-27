# Progress

## Current stage
Stage 1 COMPLETE (quiz passed 2026-12-28). Remaining before Stage 2: write the README. Curriculum stage 8 (papers) removed by choice on 2026-12-27; the total is now about 65-90 hours.

## What I've built
- Repo set up: CLAUDE.md, PROGRESS.md, .gitignore, .claude/settings.json, git initialized, .venv created.
- counts.py: reads input.txt (Tiny Shakespeare, 1,115,394 chars, 65 unique) and counts single characters and adjacent pairs.
  - subsequent_char(c): the top 5 followers of c.
  - probs_after(c): a dict {next_char: P(next | c)}, which sums to 1.
  - generate(start, length): samples a chain with random.choices, weighted by probs_after.
  - loss(): average negative log-likelihood. Builds a dict of dicts {c: probs_after(c)} once, then loops over the unique pairs in doubleChars, adding count * log P(nxt | c), and divides by the summed counts. Result: 2.4525.
- Commits: 814498a (counts), 89a6fad (probabilities), 80fd39c (generator), 881a3f0 (loss).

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
- Quiz: I explained counting vs summing with an example, greedy vs sampling, and that the bigram model's limit is one character of memory and a table that is counted, not learned.
- Perplexity as a fair die: uniform over 65 = a 65-sided die (ln 65 = 4.17); bigram ≈ an 11.6-sided die; perfect = a 1-sided die (e^0 = 1).
- An unseen pair: the code throws a KeyError at the lookup, and mathematically -log P → ∞ as P → 0, so one unseen pair makes the whole loss infinite.
- dict.keys() returns a view that can't be indexed. Wrap it in list(). I read the traceback's last line to find this.

## Concepts still shaky
- Counting distinct keys vs summing counts: my first denominator added 1 per pair type, not the pair's count. Caught by tracing a small example.
- I forget return statements (twice: probs_after and generate).
- Log bases: I used log10 for log(65) (got 1.8) when math.log is natural log. The base has to match the loss's base.
- I skipped the predictions before running loss() and needed prompting. Do the predictions first.
- First loss draft overwrote the total (= instead of +=). Same family as the forgotten returns: check what accumulates.
- I needed the toy example (text "aab") to see what the per-character distribution was for. Worth asking again in the quiz.
- Quiz slips: I said 'ln(0) is 1' (it's ln(1) = 0; ln(0) → -∞), first said '-log(0) is 1', and said 'lower probability is better' when I meant lower loss/perplexity. Watch loss vs probability wording.
- I first described perplexity as 'how surprised' (that's the loss); it's e^loss = the effective number of choices.
- I got the countPairs number conceptually (sum of pair counts) but didn't state the exact value (N-1 = 1,115,393).
- Commit messages: I wrote "Bigram model finished" (a status). Aim for what the code does.
- Earlier: off-by-one in loop bounds, and reusing a variable name for a different type.

## Next task
1. Write README.md with my tutor's help: what the repo is (an LLM from scratch, aimed at AI safety foundations), the stage roadmap, and Stage 1 results (loss 2.45 vs uniform 4.17, perplexity ≈ 11.6, a sample of generated text), plus how to run it. I write it; the tutor reviews. Then commit (imperative message, e.g. "Add ...").
2. Optional bonus still pending (no answer given yet): with 65 characters, how many possible 5-character contexts exist, and how does that compare with the ~1.1M characters of text? What does that say about counting longer contexts?
3. Then Stage 2: a tiny neural network with hand-written backprop, no ML libraries.
