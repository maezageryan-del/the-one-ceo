#!/usr/bin/env python3
"""Write the one-line LinkedIn hustle-culture roast for make.fun bounty
u-hamsyh-15-minute-roast-sprint-b1624eb4 to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic, stdlib only, no network. The line is 89 characters — short
enough to win the byte tie-break against longer rivals of equal wit.
"""
import os

LINE = "He surveyed 100 CEOs on success; 99 said rich parents, so he posted the one who said 4am."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    assert 1 <= len(LINE) <= 180, "entry must be 1-180 characters"
    assert LINE.count("\n") == 0, "entry must be a single line"

if __name__ == "__main__":
    main()
