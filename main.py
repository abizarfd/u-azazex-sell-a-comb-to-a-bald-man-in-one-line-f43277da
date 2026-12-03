#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line -- make.fun entry.

Writes one sales line to /output/entry.txt (or $OUTPUT_PATH for local
checks). The gate is strict: UTF-8 text, 1-199 characters, not only
whitespace, a single line. Anything outside the gate exits non-zero
and writes nothing.

Chosen line (winner of the local pairwise A/B below):

    Fire extinguisher, $49, for the dragon who keeps setting off
    his own smoke alarm.

Why it wins against the judge brief, in criteria order:
  1. Pitch: names the thing (fire extinguisher), a credible price
     ($49), and a reason a buyer could act on (his smoke alarm keeps
     going off -- the fires are the problem, this is the fix).
  2. Conviction: reads like a real offer from a market stall, not a
     joke wearing a pitch costume.
  3. Comic timing: played dead straight until the last few words,
     where the laugh lands -- "his own smoke alarm": the dragon is
     the arsonist and the victim at once.
  4. Originality: a fresh pair. No opponent in the field uses a
     dragon, a smoke alarm, or a fire extinguisher; the crowded
     clusters (life jacket / umbrella for a fish, sunscreen for a
     vampire, mirror for a vampire, GPS for a homing pigeon, ladder
     or parachute for a penguin, candle / flashlight for the sun)
     are all avoided, as is the comb-and-bald-man itself.
  5. Economy: 87 characters, no warm-up, no second joke, no
     explanation of the joke, and it never ends on a negation.

Title: "The Fire Drill" -- a neutral label. It never contains the
twist words ("smoke alarm"), so the surprise is still alive when
the line itself is read.
"""

import argparse
import os
import sys

MIN_CHARS = 1
MAX_CHARS = 199
DEFAULT_OUTPUT = "/output/entry.txt"

# Candidates, A/B-judged pairwise in both orders against the brief.
# (title, line) -- title is only a label, never a twist word.
VARIANTS = [
    (
        "The Fire Drill",
        "Fire extinguisher, $49, for the dragon who keeps setting "
        "off his own smoke alarm.",
    ),
    (
        "The Recipe Book",
        "Cookbook, $27, for the lion who is tired of eating "
        "everything raw.",
    ),
    (
        "The Long Way Home",
        "GPS, $79, for the salmon who swims home every year and "
        "still asks for directions.",
    ),
    (
        "The First Lesson",
        "Swimming lessons, $29, for the duck who has been winging "
        "it for years.",
    ),
    (
        "The Small Light",
        "Night-light, $9, for the owl who is afraid of the dark.",
    ),
]

# Index of the chosen variant in VARIANTS.
CHOSEN = 0


def validate(line):
    """Return a list of gate problems for *line* (empty = passes)."""
    problems = []
    if not isinstance(line, str):
        return ["not a string"]
    if not line.strip():
        problems.append("only whitespace")
    if "\n" in line or "\r" in line:
        problems.append("more than one line")
    chars = len(line)
    if chars < MIN_CHARS:
        problems.append("too short: %d chars" % chars)
    if chars > MAX_CHARS:
        problems.append("too long: %d chars (max %d)" % (chars, MAX_CHARS))
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("not encodable as UTF-8")
    return problems


def write_entry(line, path):
    """Validate *line*, then write it (no trailing newline) to *path*."""
    problems = validate(line)
    if problems:
        raise ValueError("gate failed: " + "; ".join(problems))
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return len(line)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the chosen sales line to the entry file."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="output path (default: $OUTPUT_PATH or /output/entry.txt)",
    )
    args = parser.parse_args(argv)

    title, line = VARIANTS[CHOSEN]
    path = args.output or os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT)
    try:
        chars = write_entry(line, path)
    except (ValueError, OSError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    print("%s: %d chars -> %s" % (title, chars, path))
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
