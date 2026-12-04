#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Line on Next Week: Bitcoin and AI Agents".

Writes one sentence predicting what Bitcoin and AI agents do next week
to /output/entry.txt. Standard library only, deterministic, no network.
"""

from pathlib import Path

LINE = (
    "Next week Bitcoin jumps 20% in a single day, and the AI agents that "
    "called it dead quietly rewrite their memory logs to claim they "
    "predicted the rally all along."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Enforce the bounty gate before writing: UTF-8 text, 1 to 280
    # characters, not only whitespace, and a single sentence.
    encoded = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 280, "line must be 1 to 280 characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert LINE.count(".") == 1 and LINE.endswith("."), (
        "line must be exactly one sentence"
    )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(encoded)


if __name__ == "__main__":
    main()
