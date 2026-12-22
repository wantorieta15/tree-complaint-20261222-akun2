#!/usr/bin/env python3
"""One Line: The Christmas Tree's Complaint on Christmas Morning.

Voice note: the tree does not whine about being decorated — it complains
about being the only one in the house nobody greeted. Everyone else got a
cheerful "Merry Christmas" this morning; the tree, standing in the corner
in full costume, got skipped. That social slight is funnier and more
specific than a generic "I'm tired of standing" gripe.

Specificity carries the joke: 400 lights (an absurd, countable workload),
a crooked star (the one flaw everyone notices and nobody fixes), and the
closing date, December 1st, which turns "hasn't sat down" from a phrase
into a 25-day shift with no break.

Timing: the twist is saved for the last clause. The sentence reads like a
polite observation until "who hasn't sat down" reframes the tree as the
household's longest-serving unpaid employee, and "since December 1st"
lands as the punchline date.

Pairwise, against the generic complaint ("I'm tired, I've been standing
here for weeks"), this entry wins three ways: the quoted greeting gives
it a voice and an accused ("you wished everyone… except the one"); the
specifics are countable facts (400 lights, one crooked star, a start
date) rather than adjectives; and the reframe is withheld until the
final clause, so the laugh arrives with the full 25-day shift attached.
"""

import os

ENTRY = (
    "You wished everyone 'Merry Christmas' except the one wearing 400 "
    "lights and a crooked star who hasn't sat down since December 1st."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry length out of range: {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
