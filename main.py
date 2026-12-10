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


def main() -> None:
    validate(ENTRY)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
