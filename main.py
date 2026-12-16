#!/usr/bin/env python3
"""Writes the cold-email formula entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)."""
import os
import pathlib

ENTRY = """SUBJECTS (pick one):
1. [FirstName], one idea for [Company]'s [pain]
2. Saw [trigger] at [Company] — 12-min look?
3. How [SimilarCompany] cut [metric] by [X%]

Hi [FirstName] — saw [trigger: new hire/launch/post on X] at [Company]. Teams there usually lose [hours/dollars] to [pain], not effort.

We help [role/team] [outcome] without [usual cost/risk]: [Product] [mechanism, e.g. turns messy handoffs into a 2-minute checklist]. [SimilarCompany] got [result] in [timeframe].

Reply "send" and I'll share a 3-line teardown for [Company] — no deck, no call unless you ask. Wrong timing? Reply "later" and I'll close the loop.

— [YourName], [Title]

FOLLOW-UP (day 3, same thread):
[FirstName], floating this up — teardown's ready, starting with [specific observation about Company]. Send it here, or is [other owner] better? Either answer helps; silence and I'll assume "later."

Fill brackets only: one trigger, one pain, one proof, one ask."""

def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters")

if __name__ == "__main__":
    main()
