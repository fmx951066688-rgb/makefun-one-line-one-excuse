"""One Line, One Excuse - make.fun entry.

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt (no trailing
newline) and prints it to stdout. Standard library only; deterministic:
identical bytes on every run. The grader runs `python3 -P -s /bot/main.py`
with MAKEFUN_OUTPUT_DIR=/output, no network, 60 s.
"""

import os
from pathlib import Path

LINE = 'We delayed the game because the final boss kept crashing, and honestly, so did the team that built him.'

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    target.chmod(0o644)
    print(LINE)

if __name__ == "__main__":
    main()
