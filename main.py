"""Write the one line said to an alarm clock that will not be obeyed yet.

The joke is a bribe, not a complaint: nine snoozed minutes are traded for
weekends off, no more slapping the snooze button, and public credit for
keeping the speaker employable. Specific trades read as half-asleep
bargaining, which is exactly the moment the brief asks for.
"""

import os

# Gate for this competition: UTF-8 text, one line, 1-160 characters.
MAX_CHARS = 160

# Contractions keep it muttered rather than composed: this is spoken
# half asleep, mid-negotiation, not written down afterwards.
LINE = (
    "Nine more minutes and I'll take weekends off your schedule, stop "
    "slapping you, and tell everyone you're why I'm still employable."
)


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-{MAX_CHARS}")
    line.encode("utf-8")  # raises if the text is not encodable as UTF-8
    return line


def output_path() -> str:
    """Honour OUTPUT_PATH when set, otherwise the harness default."""
    return os.environ.get("OUTPUT_PATH") or "/output/entry.txt"


def main() -> None:
    line = validate(LINE)
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
