#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction — make.fun bounty entry.

Writes a single line naming the day the world ends, with a short funny
reason, to entry.txt. Deterministic: the same constant text on every run,
no randomness, no network, standard library only.

Draft lines (pass 1):
  1. "December 25, 2031: the world ends when Santa's sleigh, overloaded
     with same-day deliveries, finally tips the Earth's axis."
     -> the date is decoration; the joke would work on any day.
  2. "April 1, 2027: the world ends on April Fools' Day — turns out
     somebody upstairs was serious this time."
     -> the obvious April Fools' gag; every entrant will reach for it.
  3. "February 29, 2028: the world ends on Leap Day, when the calendar
     comes to collect the day we borrowed."
     -> the date IS the joke: Feb 29 is a day we only borrow every four
        years, so the calendar collecting it is one idea, not two halves.
        Picked, but "comes to collect" is flat — needs a sharper verb.

Pass 2 revision of the picked line: "comes to collect" became
"repossesses" — the calendar turns into a repo man, a fresher and more
surprising image than a polite collection, and it cuts the line from
102 to 99 characters (exact ties on win rate go to the smaller text).
"Leap Day" is named twice over in effect (Feb 29 + the words), so the
date and the reason read as one idea: we borrowed a day, and the
calendar is taking it back. 99 characters, one breath aloud.
"""

import os

ENTRY = (
    "February 29, 2028: the world ends on Leap Day, when the calendar "
    "repossesses the day we borrowed."
)


def output_path() -> str:
    """Prefer the grader's output dir, then the legacy var, then /output.

    If /output is not writable (e.g. a local run without root), fall back
    to entry.txt next to this script so the entry still lands somewhere
    the runner can find it instead of failing on a permission error.
    """
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    if base:
        return os.path.join(base, "entry.txt")
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-test")
        with open(probe, "w", encoding="utf-8") as f:
            f.write("")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main() -> None:
    # Gate self-check: the scorer requires 1-200 characters, not blank.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise SystemExit("ENTRY fails the 1-200 character gate")
    if ENTRY.count("\n"):
        raise SystemExit("ENTRY must be exactly one line")
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back verification: the file on disk must be exactly the line.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("entry.txt verification failed: bytes on disk differ")


if __name__ == "__main__":
    main()
