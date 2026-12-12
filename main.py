"""Restart Required to Update: The Honest One-Line Popup.

Writes the single entry line to the grader output directory.
The popup speaks in first person, admits it chose the worst
moment on purpose, and ends on the fake snooze button.
"""

import os
from pathlib import Path

LINE = (
    "Restart required: I waited until your 47 tabs, unsaved deck, "
    "and 2:58pm client call all mattered — "
    "'Remind me tomorrow' was never a real button."
)


def output_path() -> Path:
    # The grader mounts the repo read-only, so only ever write
    # into the designated output directory, never beside main.py.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(out_dir) / "entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {target}")


if __name__ == "__main__":
    main()
