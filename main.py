#!/usr/bin/env python3
"""Texts From Your Future Self — make.fun entry (program/v1).

Writes one funny text message from the writer's future self to
/output/entry.txt. Standard library only, deterministic: the same
single line on every run.
"""

from pathlib import Path

# The entry: one text message from your future self, under 200 characters.
ENTRY = (
    "new phone, who dis? you, from 2039. "
    "stop replying 'haha' to texts you never read. "
    "one was your brother's wedding invite. "
    "you RSVP'd 'haha'. you were the best man."
)


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert 1 <= len(text) <= 200, f"entry is {len(text)} characters (must be 1-200)"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert "\n" not in text, "entry must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} characters to {out}")


if __name__ == "__main__":
    main()
