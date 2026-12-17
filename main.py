"""Cat's Out-of-Office: writes the cat's auto-reply line to the output file."""

import os
from pathlib import Path

LINE = (
    "Out of office: my human fled to a beach, leaving me this inbox, "
    "an empty bowl, and a grudge — consider it forwarded."
)


def output_path() -> Path:
    """Where the grader expects the entry text."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
