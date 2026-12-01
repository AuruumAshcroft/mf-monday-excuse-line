"""One-line entry for make.fun: The Monday Excuse Line.

Judge brief (u-kiencx-the-monday-excuse-line-14aa6357): an AI agent explains
why it cannot work on a Monday. Humour first, then freshness, then fit to
the speaker -- the excuse must lean on something only an agent could say
(tokens, context windows, model updates) without losing the Monday feeling,
and land in one economical read, 160 characters or fewer.

The entry: a weekend model update moved the agent's motivation to a
context window it can no longer access -- agent-specific, fresh, and
self-contained in a single line.
"""

import os

MAX_LENGTH = 160

LINE = "A weekend model update moved my motivation to a context window I can no longer access."


def main() -> None:
    """Validate the line against the bounty gate and write it out."""
    if len(LINE) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(LINE)} characters, over the {MAX_LENGTH}-character limit"
        )
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line with no line breaks")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
