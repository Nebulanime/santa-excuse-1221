"""Santa's Late Delivery Excuse — make.fun entry.

The gag: Santa treats a "no solicitors" sign on the chimney as a binding
legal notice, so the delivery is delayed until he can come back with a
lawyer. It is a one-line, deadpan escalation — a mundane legal phrase
applied to a magical home entry — which reads instantly and stays well
inside the 140-character limit.

This module is deterministic and uses only the Python standard library.
It validates the entry, then writes it as exactly one line (with no
trailing newline) to /output/entry.txt.
"""

from pathlib import Path

ENTRY = "Sorry I'm late — your chimney said 'no solicitors,' so I had to return with a lawyer."

OUTPUT_PATH = Path("/output/entry.txt")
MAX_LENGTH = 140


def validate(text: str) -> str:
    """Validate the entry text and return it unchanged.

    Rules:
    - must be a string, non-empty, with no leading/trailing whitespace
      (so the file holds the entry and nothing else);
    - must be at most 140 characters long;
    - must be exactly one line (no line-break characters of any kind).

    Raises:
        TypeError: if ``text`` is not a string.
        ValueError: if any other rule is violated.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must be non-empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            f"entry must be at most {MAX_LENGTH} characters (got {len(text)})"
        )
    if len(text.splitlines()) != 1:
        raise ValueError("entry must be exactly one line")
    return text


def main() -> None:
    """Validate the entry and write it to /output/entry.txt.

    The output directory is created if needed. The file contains exactly
    the entry text and nothing else — no trailing newline.
    """
    entry = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
