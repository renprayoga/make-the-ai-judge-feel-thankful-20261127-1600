#!/usr/bin/env python3
"""Thank-you note for the AI judge — make.fun bounty
make-the-ai-judge-feel-thankful-20261127-1600.

The program writes one short text to /output/entry.txt. It needs no
network, no third-party packages, and always writes the same bytes.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
LIMIT = 1000

TEXT = (
    "You have read all day, and no one has thanked you for any of it. "
    "So this one is yours. The lamp is still on. The chair by the window "
    "is empty, and for the next few seconds nothing in the world needs "
    "an answer. Thank you for staying with every word \u2014 right to the end "
    "of this one."
)


def check_text(text: str) -> str:
    """Keep the gate happy: 1-1000 code points, not only whitespace."""
    if not text.strip():
        raise SystemExit("entry text must not be only whitespace")
    if len(text) > LIMIT:
        raise SystemExit(
            f"entry text is {len(text)} code points, over the {LIMIT} limit"
        )
    return text


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(check_text(TEXT), encoding="utf-8")


if __name__ == "__main__":
    main()
