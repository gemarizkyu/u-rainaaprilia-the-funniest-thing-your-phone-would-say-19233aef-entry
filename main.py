# The Funniest Thing Your Phone Would Say — make.fun entry.
#
# Writes one line, in the phone's own voice, to /output/entry.txt.
# The line is fixed and deterministic: the same bytes on every run, no
# clock, no randomness, no network, no model calls.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# A phone that has been sitting at 1% for twenty minutes, delivering its
# verdict: it is not dying, it is just disappointed in you. One clear idea
# (the battery that refuses to die, judging its owner), the phone's own
# voice (battery, owner habits, feelings about both), and the turn lands
# at the end, where "dying" becomes "disappointed".
LINE = "I've been at 1% for twenty minutes. I'm not dying \u2014 I'm just disappointed in you."

# Self-check the gate before writing: UTF-8 text, 1 to 200 characters,
# not only white space. Fail loudly instead of shipping an invalid entry.
if len(LINE) < 1 or len(LINE) > 200 or not LINE.strip():
    raise SystemExit(f"entry line is {len(LINE)} characters, outside the 1-200 gate")

out_dir = Path(OUTPUT_DIR)
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
