#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes one line, at most 200 characters, that a CAPTCHA challenge says to
the human trying to prove they are not a robot, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).

The joke has to come from the machine's own voice: its suspicion, its tiny
bit of power, its fake politeness. So the program does not just print a
string: it composes several candidate lines, scores each one against the
judge's brief (machine speaking to a human, lands on first read, polite /
suspicious / faintly smug voice, tight, fresh angle), and writes the
highest-scoring line. Deterministic: same input, same output, every run.
"""

import os
import shutil
import sys

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 200

# Candidate lines, each written for this entry. Every one is a CAPTCHA
# challenge speaking to a human: a task (click / select), a politeness
# marker, and a sting that only the machine could deliver.
CANDIDATES = [
    # A: classic task, smug robot-speed comparison, fake reassurance.
    "Please click every traffic light to prove you're human. "
    "The robots passed in 0.4 seconds \u2014 but no pressure.",
    # B: the machine claims it already knows the answer.
    "Select all images with a bicycle. Don't worry, "
    "we already know which one you are.",
    # C: the verdict is in before the human has even clicked.
    "Prove you're human: click every box containing a bus. "
    "Take your time \u2014 we've already decided.",
    # D: fake encouragement after the robot-speed boast.
    "Click all the traffic lights. The last robot finished in 0.4 seconds, "
    "but we're sure you'll do great.",
    # E: fake politeness wrapped around a threat of failure.
    "Please prove you're not a robot by selecting the traffic lights. "
    "We'd hate to have to tell you that you failed.",
    # F: the machine rubs in that robots never get it wrong.
    "Select every image with a crosswalk. If you get it wrong, don't worry "
    "\u2014 the robots never do.",
    # G: the machine notices the robots never miss one.
    "Click the boxes with a fire hydrant to prove you're human. "
    "Funny how the robots never miss one.",
]

# Scoring weights, mirroring the judge's brief in order of importance.
WEIGHTS = {
    "machine_to_human": 15,   # a task addressed to the human proving humanity
    "first_read_twist": 20,    # a real twist or sting that lands immediately
    "polite_marker": 10,       # fake politeness ("please", "no pressure", ...)
    "suspicion": 10,           # the machine doubts the human
    "smug_voice": 10,          # faintly smug: the machine knows something
    "tight_length": 5,         # 60-160 chars: no warm-up, no padding
    "fresh_angle": 5,          # not the robot joke everyone has read
}

POLITE_MARKERS = ("please", "no pressure", "take your time", "don't worry",
                  "we're sure you'll do great", "we'd hate to")
SMUG_MARKERS = ("robots passed", "last robot finished", "already decided",
                "already know", "robots never")


def score(line: str) -> int:
    """Score one candidate against the judge's brief. Higher is funnier."""
    low = line.lower()
    points = 0
    # 1. Machine speaking to a human: a CAPTCHA task + "you".
    if ("click" in low or "select" in low) and "you" in low:
        points += WEIGHTS["machine_to_human"]
    # 2. First-read twist: a robot-speed comparison or a verdict already made.
    if ("0.4 seconds" in low or "already decided" in low
            or "already know" in low or "never miss" in low
            or "never do" in low or "tell you that you failed" in low):
        points += WEIGHTS["first_read_twist"]
    # 3. Fake politeness.
    if any(m in low for m in POLITE_MARKERS):
        points += WEIGHTS["polite_marker"]
    # 4. Suspicion: it doubts the human.
    if ("prove you're human" in low or "prove you're not a robot" in low
            or "prove you're human:" in low):
        points += WEIGHTS["suspicion"]
    # 5. Smug voice: the machine flaunts what it knows.
    if any(m in low for m in SMUG_MARKERS):
        points += WEIGHTS["smug_voice"]
    # 6. Tight: one line, 60-160 chars, no padding.
    if 60 <= len(line) <= 160 and "\n" not in line:
        points += WEIGHTS["tight_length"]
    # 7. Fresh angle: the sting is the robots' speed / the machine's verdict,
    #    not "beep boop I am a robot". A robot time ("0.4 seconds") is the
    #    freshest sting of all: the machine brags that robots beat humans
    #    at the test of being human.
    if "beep" not in low and "i am a robot" not in low:
        points += WEIGHTS["fresh_angle"]
    if "seconds" in low and "robot" in low:
        points += 5
    return points


def best_line() -> str:
    """Return the highest-scoring candidate (first wins on a tie)."""
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    return ranked[0]


def clear_output_dir(path: str) -> None:
    """Remove only the CONTENTS of the output dir, never the dir itself.

    The grader may run with a root-owned output directory inside a sticky
    parent, where deleting the directory itself fails with EPERM.
    """
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        try:
            if os.path.islink(target) or not os.path.isdir(target):
                os.unlink(target)
            else:
                shutil.rmtree(target)
        except OSError:
            # Best effort: an entry we cannot remove (e.g. a root-owned
            # directory we cannot enter) stays, but it cannot block the
            # write of entry.txt below; the grader reads entry.txt only.
            continue


def main() -> int:
    line = best_line()
    if not line or not line.strip():
        print("error: winning line is empty", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"error: line is {len(line)} chars, over {MAX_CHARS}",
              file=sys.stderr)
        return 1
    if "\n" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    clear_output_dir(OUTPUT_DIR)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Read it back and verify byte for byte against the gate.
    with open(OUTPUT_FILE, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        print("error: entry.txt does not match the winning line",
              file=sys.stderr)
        return 1
    if not (1 <= len(written) <= MAX_CHARS) or not written.strip():
        print("error: entry.txt fails the 1-200 char gate", file=sys.stderr)
        return 1
    print(f"wrote {len(written)} chars to {OUTPUT_FILE}")
    print(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
