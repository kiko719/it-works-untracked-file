"""It Works on My Machine: One Line Excuse — entry program (stdlib only).

Writes one 179-character line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), then reads it back and verifies it
byte-for-byte against the line below.

The joke: the fix was never the code — it was a file git never saw.
`fix-final-v2.py` has sat untracked in `git status` since Tuesday,
and production only deploys what git can see. Specific, true, and
every developer has lived it: green locally, missing everywhere
else, because the one file that mattered was never committed.
"""

import os
import sys

LINE = (
    "It works on my machine \u2014 the fix lives in fix-final-v2.py, "
    "a file I never committed; it has sat untracked in git status "
    "since Tuesday, and production only deploys what git can see."
)


def check_line(line: str) -> None:
    """Gate checks on the line itself before anything is written."""
    assert line == line.strip(), "line must not start/end with whitespace"
    assert "  " not in line, "line must not contain double spaces"
    assert "\n" not in line and "\r" not in line, "line must be single-line"
    assert line.strip(), "line must not be only whitespace"
    assert 1 <= len(line) <= 200, f"length {len(line)} outside 1..200"


def main() -> int:
    check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    with open(path, "r", encoding="utf-8") as fh:
        back = fh.read()
    assert back == LINE, "round-trip mismatch"
    assert 1 <= len(back) <= 200, "entry.txt outside 1..200 chars"
    print(LINE)
    print(f"chars: {len(LINE)} -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
