#!/usr/bin/env python3
"""My Houseplant Died, One Sentence: Its Funniest Excuse.

Writes the single entry sentence to /output/entry.txt (the make.fun
gate path), falling back to a local output/ folder when /output is
not writable, so the entry can be tested anywhere.
"""

import os

# The excuse, in the plant's own wounded voice: the owner came home
# from holiday tanned, hydrated and perfumed, while the plant spent
# two weeks licking condensation off the window like a Victorian
# orphan. The contrast is the joke -- every luxury detail on the
# owner's side makes the plant's one source of water sadder.
LINE = (
    "Sorry I died — you came back from holiday tanned, hydrated, "
    "and in duty-free perfume, while I'd spent two weeks licking "
    "condensation off your window like a Victorian orphan."
)

MAX_CHARS = 200  # gate: /output/entry.txt is UTF-8 text of 1 to 200 characters


def validate(line: str) -> None:
    """Mirror the sealed gate locally so a bad edit fails here, not
    there: UTF-8 text, 1-200 characters, not only whitespace.
    The brief adds: one sentence, no links, no account names and
    no personal details."""
    assert line.strip(), "entry must not be only whitespace"
    assert line == line.strip(), "entry must have no edge whitespace"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} chars, got {len(line)}"
    )
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert "  " not in line, "entry must have no double spaces"
    assert line.count(".") == 1 and line.endswith("."), (
        "entry must be a single sentence"
    )
    assert "http" not in line and "www." not in line, "entry must have no links"
    assert "@" not in line, "entry must have no account names"
    line.encode("utf-8")


def main() -> None:
    validate(LINE)

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".write-probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)

    print(LINE)
    print(f"{len(LINE)} characters -> {out_path}")


if __name__ == "__main__":
    main()
