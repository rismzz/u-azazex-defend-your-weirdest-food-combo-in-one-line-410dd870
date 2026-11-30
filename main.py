#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line — one line under 200
characters defending a weird food combo.
Writes the line verbatim to entry.txt.

The defence works because it never apologises: it turns the combo into a
deliberate flavour argument — salt taming sweet, crunch answering cream —
so the line reads like a dare that paid off, not a guilty confession.
A judge reads entries one line at a time and keeps the most convincing
defence, so the sentence is built to land on its own: a claim, two
reasons, and a punchline that makes the weirdness sound intentional.

Deterministic, stdlib only, no network, no randomness, no file reads
outside the repository.
"""

import os
from pathlib import Path

LINE = "Peanut butter and pickles isn't weird — the salt tames the sweet, the crunch answers the cream, and every bite tastes like the sandwich dared itself to be delicious."

MAX_CHARS = 199


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars (max {MAX_CHARS})"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
