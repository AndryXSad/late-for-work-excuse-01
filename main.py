#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single line -- the funniest late-for-work excuse -- to
``entry.txt`` inside the output directory (``MAKEFUN_OUTPUT_DIR`` when set,
``/output`` otherwise). Standard library only, deterministic, no network.

The line: a morning coffee run goes wrong when the barista misspells the
speaker's name on the cup, and proving his own identity eats ten minutes.
It names the lateness, lands its laugh on an absurd escalation rather than
a pun on "late", sounds like something said straight-faced at the office
door, stays one tight line, and avoids the traffic / alarm / flat-tyre /
oversleeping routines entirely.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 the barista spelled my name wrong on my coffee "
    "cup, and I spent ten minutes proving I am me."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
