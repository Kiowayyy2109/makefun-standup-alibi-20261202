"""Standup Alibi Sprint entry.

Writes a single-sentence excuse for missing the morning standup to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt),
then verifies the written file byte-for-byte.

Python 3 standard library only. No network. Deterministic.
"""

import os
import sys

ENTRY = (
    'I missed standup because my phone autocorrected "standup" '
    'to "stand up paddleboarding" and booked me onto a lake.'
)

MIN_LEN = 1
MAX_LEN = 180


def main() -> int:
    if not ENTRY.strip():
        print("error: entry is empty", file=sys.stderr)
        return 1
    if ENTRY != ENTRY.strip():
        print("error: entry has leading or trailing whitespace", file=sys.stderr)
        return 1
    if not MIN_LEN <= len(ENTRY) <= MAX_LEN:
        print(
            "error: entry is %d characters, must be %d-%d"
            % (len(ENTRY), MIN_LEN, MAX_LEN),
            file=sys.stderr,
        )
        return 1
    if "\n" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    payload = ENTRY + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)

    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload.encode("utf-8"):
        print("error: written file does not match entry", file=sys.stderr)
        return 1

    print("wrote %s (%d characters)" % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
