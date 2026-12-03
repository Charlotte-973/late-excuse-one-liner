#!/usr/bin/env python3
"""Entry for make.fun bounty "Funniest Late Excuse: One Sentence, Judged".

Writes one sentence, the funniest excuse for arriving late to a meeting,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic:
the same bytes on every run. Standard library only, no network, no clock.
"""

import os

SENTENCE = (
    "My GPS rerouted me through a medieval jousting tournament, where "
    "a knight named Greg unhorsed me twice."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    if not 1 <= len(SENTENCE) <= 199:
        raise SystemExit("entry must be 1-199 characters")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
