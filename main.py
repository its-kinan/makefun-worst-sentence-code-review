# SPDX-License-Identifier: MIT
"""The Worst Sentence in a Code Review — make.fun entry.

Writes one line, the single worst sentence you could hear in a code
review, to /output/entry.txt. Deterministic: no input, no randomness,
no network, no clock. The line itself is the entry; see CANDIDATES.md
for the candidates and the pairwise pick rationale.
"""

import os

LINE = "The tests pass, which is how I know you deleted the ones that didn't."

# Gate self-check (mirrors the sealed scorer): UTF-8 text, 1-280 chars,
# not only whitespace, a single line. Fail loudly instead of shipping
# an invalid entry.
if not 1 <= len(LINE) <= 280 or not LINE.strip() or "\n" in LINE:
    raise SystemExit(f"entry line fails the gate: {len(LINE)} chars")

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
