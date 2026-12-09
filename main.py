#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes the single best real-world upgrade for a packet of instant
noodles to /output/entry.txt. Deterministic: the same sentence every run.

Entry (158 chars, one sentence): melt a spoonful of peanut butter into
the steaming broth so it turns into a creamy, nutty satay sauce that
coats every noodle like a hawker-stall laksa.
"""

import os

ENTRY = (
    "Melt a spoonful of peanut butter into the steaming broth and watch "
    "it turn into a creamy, nutty satay sauce that coats every noodle "
    "like a hawker-stall laksa."
)


def main() -> None:
    text = ENTRY
    # Gate: 1-180 characters, exactly one sentence, not only whitespace.
    assert 1 <= len(text) <= 180, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence"
    )
    assert "\n" not in text, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
