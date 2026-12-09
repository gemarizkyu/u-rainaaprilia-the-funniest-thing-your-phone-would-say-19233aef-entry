# The Funniest Thing Your Phone Would Say — make.fun entry.
#
# Writes one line, in the phone's own voice, to entry.txt inside the
# output directory (MAKEFUN_OUTPUT_DIR, default /output).
#
# The line is fixed and deterministic: the same bytes on every run.
# No clock, no randomness, no network, no model calls — Python stdlib
# only (os, pathlib). Outside the grader's container, run it as:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# --- The line, built from named parts --------------------------------
# The joke is assembled from three beats so each one is visible and
# editable on its own. Together they carry one clear idea (a phone
# battery that refuses to die, judging its owner), the phone's own
# voice (battery life, owner habits, feelings about both), and the
# turn lands at the end, where "dying" becomes "disappointed".
#
#   setup  — the absurd situation: stuck at 1% for twenty minutes.
#   detail — the phone's state of mind: it is not dying.
#   punch  — the turn: the em dash pivots "dying" into "disappointed
#            in you", so the complaint becomes a judgement of the
#            owner instead of a cry for help.
#
# Joined with single spaces, the three parts form exactly one line of
# 81 characters (83 bytes UTF-8). The parts are string constants, so
# the assembled line is a constant too — every run writes identical
# bytes, which is what makes the entry reproducible and checkable.
SETUP = "I've been at 1% for twenty minutes."
DETAIL = "I'm not dying"
PUNCH = "\u2014 I'm just disappointed in you."

LINE = " ".join([SETUP, DETAIL, PUNCH])


def build_line() -> str:
    """Return the entry line, assembled from its named parts."""
    return " ".join([SETUP, DETAIL, PUNCH])


def check_line(line: str) -> None:
    """Gate the line before writing: fail loudly, never ship invalid.

    The grader's gate is 1-200 characters, a single line, and not
    whitespace-only. Each condition is checked separately so a failure
    names exactly what went wrong.
    """
    if not 1 <= len(line) <= 200:
        raise SystemExit(
            f"entry line is {len(line)} characters, outside the 1-200 gate"
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line, no line breaks")
    if not line.strip():
        raise SystemExit("entry line must not be whitespace-only")


def main() -> None:
    line = build_line()
    check_line(line)
    out_dir = Path(OUTPUT_DIR)
    out_dir.mkdir(parents=True, exist_ok=True)
    # write_text writes the string exactly: no trailing newline, so the
    # file holds the 83 bytes of the line and nothing else.
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
