"""One Line, One Excuse entry writer.

Writes the single excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt with no
trailing newline, and prints the same line to stdout. Standard library
only, no network, fully deterministic: two runs write identical bytes.
The grader runs `python3 -P -s /bot/main.py` with MAKEFUN_OUTPUT_DIR=/output.
"""

import os
from pathlib import Path

LINE = "We delayed the game because the final boss kept crashing, and honestly, so did the team that built him."

OUTPUT_NAME = "entry.txt"


def entry_path() -> Path:
    # An explicitly empty MAKEFUN_OUTPUT_DIR means "use the default".
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_dir = Path(raw)
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / OUTPUT_NAME


def write_entry() -> Path:
    target = entry_path()
    target.write_text(LINE, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> None:
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
