#!/usr/bin/env python3
"""The Painfully Honest Out-of-Office — make.fun entry (program/v1).

Writes a single painfully honest but still polite out-of-office
auto-reply (one sentence, at most 200 characters) to /output/entry.txt.
Deterministic: the same bytes on every run.
"""

import os

REPLY = (
    "Out of office until Monday \u2014 honestly, my inbox is 400 emails deep "
    "and I've stopped pretending I'll answer them all, so I'll reply when "
    "I'm back, newest first."
)


def main() -> None:
    # Gate self-check (RULES.txt): UTF-8 text, 1-200 chars, not only whitespace.
    assert 1 <= len(REPLY) <= 200, "reply must be 1-200 characters"
    assert REPLY.strip(), "reply must not be whitespace-only"
    assert REPLY.count(".") == 1, "reply must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(REPLY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
