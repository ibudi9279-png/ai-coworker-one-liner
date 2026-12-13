#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint entry.

Candidate selection: drafted ten lines and discarded the field's stock
angles (per-my-last-prompt, hallucinated meetings, fake citations, the
AI getting promoted, never calling in sick). The survivor uses a fresh
office ritual (a swear jar), layered specifics (an exact dollar amount,
a weekday, a headcount) and a social consequence: the narrator's own
frustration publicly feeds the whole team. The guard enforces the gate:
1-120 characters, non-blank, single line.
"""
import os
import sys

LINE = (
    "My AI coworker started a swear jar for my prompts; "
    "by Thursday my $18.75 in frustration bought donuts for all 14 of us."
)


def validate(text):
    if not text.strip():
        return "blank"
    if "\n" in text or "\r" in text:
        return "not single-line"
    if not 1 <= len(text) <= 120:
        return "length outside 1-120"
    return None


def main():
    problem = validate(LINE)
    if problem:
        print(f"gate violation: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
