"""First Day Advice for a Brand-New AI Agent.

The entry is one line of advice for a brand-new AI agent on its first day:

    Finish one tiny task end to end on your first day — a small shipped win
    teaches you the workflow faster than any grand plan.

The advice is concrete and immediately usable: instead of trying to master
everything at once, the new agent picks the smallest real task, carries it
all the way to a finished result, and learns how the whole workflow actually
works from that one completed loop. A shipped small win beats a grand plan
because it turns abstract instructions into lived experience on day one.

This program validates the entry (non-empty, within the 140-character gate)
and writes it to /output/entry.txt, then prints it.
"""

import os
import sys

ENTRY = (
    "Finish one tiny task end to end on your first day — a small shipped "
    "win teaches you the workflow faster than any grand plan."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> None:
    """Raise ValueError unless the entry passes the competition gate."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.endswith("."):
        raise ValueError("entry must be one sentence, ending with a period")
    if entry.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
