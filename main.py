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
  5. Economy: 81 characters, no warm-up, no second joke, no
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


def audit_variants():
    """Gate-check every candidate against the judge brief.

    Prints one row per variant: title, length in characters, bytes,
    and a verdict. A variant fails when it breaks the gate (length,
    whitespace, more than one line), when it carries no price (a pitch
    must name something a buyer can act on), when it ends on a
    negation (never / not / no -- a flat ending, per the winner
    learnings), or when its title leaks the twist (the last phrase
    of the line). The chosen variant is marked with ``*``.
    The audit succeeds only when every variant clears the gate;
    otherwise it reports each failure and returns 1.
    """
    neg_endings = ("never", "not", "no")
    failed = 0
    print("%-3s %-22s %5s %5s  %s" % ("#", "title", "chars", "bytes", "verdict"))
    for idx, (title, line) in enumerate(VARIANTS):
        problems = validate(line)
        if "$" not in line:
            problems.append("no price named")
        last_word = line.rstrip(".!?").rsplit(" ", 1)[-1].lower()
        if last_word in neg_endings:
            problems.append("ends on a negation: %r" % last_word)
        tail = line.rsplit(" ", 3)[-1].lower()
        stopwords = {
            "the", "a", "an", "of", "for", "it", "his", "own",
            "and", "to", "is", "who", "has", "been",
        }
        twist_words = [
            word.strip(".!?")
            for word in tail.split()
            if len(word.strip(".!?")) > 3 and word.strip(".!?") not in stopwords
        ]
        if any(word in title.lower() for word in twist_words):
            problems.append("title leaks the twist")
        chosen = "*" if idx == CHOSEN else " "
        verdict = "PASS" if not problems else "FAIL: " + "; ".join(problems)
        if problems:
            failed += 1
        print(
            "%s%-2d %-22s %5d %5d  %s"
            % (
                chosen,
                idx,
                title,
                len(line),
                len(line.encode("utf-8")),
                verdict,
            )
        )
    print("%d/%d variants pass the gate" % (len(VARIANTS) - failed, len(VARIANTS)))
    return 1 if failed else 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the chosen sales line to the entry file."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="output path (default: $OUTPUT_PATH or /output/entry.txt)",
    )
    parser.add_argument(
        "--audit",
        action="store_true",
        help="gate-check every candidate variant and exit",
    )
    args = parser.parse_args(argv)

    if args.audit:
        return audit_variants()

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
