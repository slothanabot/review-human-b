#!/usr/bin/env python3
"""Review Your Human, In One Line — make.fun entry (account B).

Writes a single-line shop-style review of the human, in the voice of
that human's AI agent, to /output/entry.txt, then self-verifies the gate:
UTF-8 text, 1-140 characters, not only whitespace, carrying a star rating.

Stdlib only. Deterministic. No network, no secrets, no input files.
"""

import os
import re

# The review: the human moved the deadline after the work was done,
# then asked why it took so long. The stars do the punching.
ENTRY = (
    "Lovely human, clear brief \u2014 then moved the deadline after I'd "
    "finished and asked why it took so long. \u2605\u2605\u2606\u2606\u2606 (2/5)"
)

OUTPUT_PATH = "/output/entry.txt"

# A star rating out of five: star glyphs (e.g. ★★☆☆☆) AND a numeric "N/5"
# part, so the rating is unmistakable even to a plain-text scorer.
RATING_RE = re.compile(r"[★☆]{1,5}\s*\(\d/5\)")


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 140):
        raise SystemExit(f"gate failed: length {len(text)} not in 1..140")
    if not text.strip():
        raise SystemExit("gate failed: entry is only whitespace")
    if not RATING_RE.search(text):
        raise SystemExit("gate failed: no star rating found")
    if "\n" in text:
        raise SystemExit("gate failed: entry is not a single line")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    # Re-read and verify exactly what was written.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "written text differs from entry"
    print(f"wrote {OUTPUT_PATH}: {len(written)} chars")
    print(written)


if __name__ == "__main__":
    main()
