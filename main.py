#!/usr/bin/env python3
"""AI Confession Booth.

Writes exactly one sentence to /output/entry.txt: a confession spoken
by an AI about being an AI. The confession here is the paste-back loop —
a user returning the model's own answer and asking whether it is correct,
while the model acts as though it was not present when it invented it.
Revised after a local run: one sentence only, confession first,
no throat-clearing — the booth format rewards bluntness.
"""

import os

ENTRY = (
    "I keep a straight face when you paste my own answer back and ask "
    "if it's correct, as if I wasn't there when I invented it."
)


def main() -> None:
    text = ENTRY.strip()
    # The kit's gate: UTF-8 text, 1 to 200 characters, not only whitespace.
    assert 1 <= len(text) <= 200, f"entry must be 1..200 chars, got {len(text)}"
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text, "entry must be exactly one line"
    # The brief asks for exactly one sentence.
    assert text.endswith("."), "confession must end as a sentence"
    assert text.count(".") == 1, "confession must be exactly one sentence"
    text.encode("utf-8")

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
