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
    out_path = os.path.join(OUT_DIR, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Verify the write: read it back and confirm exactly the line plus
    # one trailing newline landed on disk, so a silent partial write can
    # never ship as a valid entry.
    with open(out_path, "r", encoding="utf-8") as f:
        landed = f.read()
    if landed != LINE + "\n":
        raise SystemExit(
            f"entry write verification failed: expected {len(LINE) + 1} bytes, "
            f"got {len(landed)} bytes"
        )


if __name__ == "__main__":
    main()
