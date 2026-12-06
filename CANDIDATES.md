# Candidates — The Worst Sentence in a Code Review

Built in-session 2026-12-06 (WIB), local pairwise judging against the
bounty's own judge criteria, in order: (1) really is one such worst
sentence, (2) funnier, (3) specific about real code-review work, (4)
sounds like something a person would actually say, (5) fresh angle.

## Candidates

1. The tests pass, which is how I know you deleted the ones that didn't.
2. I approved it because the PR description said 'small fix' and I believed it.
3. This works, but only because the bug in the old code and the bug in your code cancel out.
4. Can we rename data2 to something that tells me what it is, or is that a secret?
5. LGTM, but I didn't actually read the diff — the variable names looked confident.
6. Your PR description says 'fixes everything' and the diff deletes the test suite, so technically, yes.

## Pairwise results (winner: candidate 1, 5 wins / 5)

- 1 vs 2: 1 wins. Both are reviewer confessions, but 1's twist lands
  instantly and names the concrete thing (the tests); 2 leans on the
  PR description alone and the joke is gentler.
- 1 vs 3: 1 wins. 3 is clever but wordier and needs a beat to parse
  ("cancel out"); 1 is one breath, 69 chars, and the accusation is the punchline.
- 1 vs 4: 1 wins. 4 is a good zinger about a variable name, but it is a
  polite request; 1 cuts deeper — it accuses the author of hiding failure.
- 1 vs 5: 1 wins by a hair. 5's "the variable names looked confident" is
  a great phrase, but 1's reversal ("which is how I know") is tighter
  and more specific to review work (tests, not just the diff).
- 1 vs 6: 1 wins. 6 is long and constructed, two clauses doing the work
  of one; 1 says the same betrayal in half the words.

Calibration note: no saturation — the pairwise rounds separated a clear
winner. All six are one-liners in the same family (no stock "doesn't
compile" / "works on my machine" lines anywhere), so the pick fell to
criteria 2–5 as the brief instructs, and candidate 1 leads on every one:
funniest twist, most specific (the test suite), most like a real sentence
across a desk, freshest angle (the passing tests are the evidence against you).

## Pick

Candidate 1. 69 chars, one line, no setup, no explanation.
