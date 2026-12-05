#!/usr/bin/env python3
"""bitcoin-ai-2027-line: write one bold 2027 prediction to /output/entry.txt.

The line bets on who buys, not on a price: by December 2027 the biggest
Bitcoin buyer will not be a country or a fund, but an AI agent paying for
compute. The claim names Bitcoin, AI and 2027, commits to a checkable
outcome, and closes on a turn instead of a slogan.

Standard library only, no network. Deterministic: the same bytes on every run.
"""

import os
import sys

# One line, built from three beats so each can be checked on its own: the
# deadline inside 2027, the claim about who the biggest buyer is not, then
# the turn naming who it is and what the money is for.
CLAUSES = (
    "By December 2027,",
    "the biggest Bitcoin buyer won't be a country or a fund",
    "\u2014 it will be an AI agent paying for compute.",
)

LINE = " ".join(CLAUSES)

MIN_LEN = 1
MAX_LEN = 180


def problems(text: str) -> list:
    """Return every gate violation for the entry text (empty means valid)."""
    found = []
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        found.append(f"entry is {len(text)} code points, must be {MIN_LEN}-{MAX_LEN}")
    stripped = text.strip()
    if not stripped:
        found.append("entry must not be only white space")
    if text != stripped:
        found.append("entry must not start or end with white space")
    if "\n" in text or "\r" in text:
        found.append("entry must be a single line")
    if "  " in text:
        found.append("entry must not hold doubled spaces (padding)")
    if not stripped.endswith("."):
        found.append("entry must end as one sentence")
    for word in ("Bitcoin", "AI", "2027"):
        if word not in text:
            found.append(f"entry must name {word}")
    return found


def main() -> int:
    if len(CLAUSES) != 3:
        print("line must be built from exactly three clauses", file=sys.stderr)
        return 1
    text = LINE
    bad = problems(text)
    if bad:
        for item in bad:
            print(item, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # chmod is best-effort: in the grading sandbox /output is a root-owned
    # mount and the program runs as uid 65534, so chmod there raises EPERM.
    # The entry file itself is what matters; a failed chmod must not fail
    # the run. (The output directory itself is never chmodded or removed.)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    # Read the file back as bytes and confirm they match the line exactly.
    with open(path, "rb") as f:
        if f.read() != text.encode("utf-8"):
            print("entry.txt does not match the prediction line", file=sys.stderr)
            return 1
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
