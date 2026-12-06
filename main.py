"""Write one 2027 chaos forecast line to /output/entry.txt.

The line is a single sentence: a concrete scene, a number, and words a
person would say out loud when the crisis lands.
"""

import os

LINE = "By March 2027 my landlord charges $40 a month for the elevator, cash only, and calls it a vertical convenience fee."

MAX_CHARS = 140


def main():
    line = LINE
    if not line or not line.strip():
        raise SystemExit("entry line is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            "entry line is %d chars, over the %d limit" % (len(line), MAX_CHARS)
        )
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
