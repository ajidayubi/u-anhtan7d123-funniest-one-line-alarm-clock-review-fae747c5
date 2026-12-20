#!/usr/bin/env python3
"""Nine Minutes' Freedom — one-line alarm clock review entry.

Scores several candidate one-line reviews on humour, specificity and
word economy, then writes the winner to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR (default /output).
Standard library only; runs from any working directory.
"""

import os
import re

CANDIDATES = [
    "★★★★☆ It wakes me up every morning. I hate mornings and Mondays.",
    "★★★☆☆ Loud alarm clock, snooze button works, battery lasts a "
    "while, decent value for money overall.",
    "★★★★★ My alarm clock screams at 6:30 and the snooze button "
    "gives me nine more minutes of sleep every day.",
    "★☆☆☆☆ One star. Beeps too early, too loud, snooze too short.",
    "★★★★★ My alarm clock's snooze button is a hostage negotiator: "
    "one slap buys nine minutes' freedom, then the screaming resumes "
    "at 6:39.",
]

# Words that signal a comic twist or metaphor rather than a plain report.
HUMOUR_WORDS = {
    "hostage", "negotiator", "screaming", "slap", "buys", "freedom",
    "resumes", "torture", "enemy", "war", "ransom", "betrayal",
}

# Concrete details that tie the line to this exact clock.
SPECIFIC_PHRASES = ("alarm clock", "snooze", "button", "minutes", "glow")

TIME_RE = re.compile(r"\b\d{1,2}:\d{2}\b")
WORD_RE = re.compile(r"[a-z']+")


def score(line):
    """Rate one candidate: humour first, then specificity, then economy."""
    words = WORD_RE.findall(line.lower())
    humour = 3.0 * sum(1 for w in words if w in HUMOUR_WORDS)
    if ":" in line:  # a colon usually sets up the punchline turn
        humour += 2.0
    specificity = 2.0 * sum(1 for p in SPECIFIC_PHRASES if p in line.lower())
    if TIME_RE.search(line):
        specificity += 3.0
    stars = line.count("★")
    # Word economy: reward lines that use the budget without padding;
    # very short lines waste it, lines near the cap risk bloat.
    economy = -abs(len(line) - 120) / 40.0
    return humour + specificity + stars + economy


def pick_winner(candidates):
    """Return the highest-scoring candidate inside the 1-140 gate.

    Ties break toward the shorter line: same joke, fewer characters.
    """
    valid = [c for c in candidates if 1 <= len(c) <= 140 and c.strip()]
    if not valid:
        raise ValueError("no candidate inside the 1-140 character gate")
    return max(valid, key=lambda c: (score(c), -len(c)))


def main():
    winner = pick_winner(CANDIDATES)
    # Final gate check before anything reaches the judge.
    assert 1 <= len(winner) <= 140 and winner.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(winner + "\n")


if __name__ == "__main__":
    main()
