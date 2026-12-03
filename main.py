#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun entry.

Writes a single brutally honest, slightly unpopular truth about everyday
life and the internet to /output/entry.txt.

The entry is one fixed sentence, chosen because it is the thing people
half know but rarely admit out loud: being left unanswered is almost
never about the other person being busy. It is plain, tight, and easy
to repeat from memory — the whole contest turns on the line itself,
so the program does nothing cleverer than deliver it exactly.

Deterministic: no input, no randomness, no network, no clock. Every
run writes the same bytes.
"""

import os
import sys

# The entry: exactly one sentence, 1-200 characters.
ENTRY = (
    "Most people aren't too busy to reply; "
    "they're just deciding whether you're worth the effort."
)


def main() -> int:
    text = ENTRY.strip()

    # Gate self-check: the sealed scorer requires UTF-8 text of
    # 1 to 200 characters, not only white space, in one sentence.
    if not 1 <= len(text) <= 200:
        print(f"entry length {len(text)} outside 1-200", file=sys.stderr)
        return 1
    if text != ENTRY:
        print("entry changed by stripping", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("entry is not exactly one sentence", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
