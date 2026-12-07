#!/usr/bin/env python3
"""Write one joke about AI agents to /output/entry.txt.

Stdlib only. Tries, in order: $MAKEFUN_OUTPUT_DIR/entry.txt,
/output/entry.txt, then entry.txt next to this script. Each target is
attempted in its own try/except OSError block; the first success wins.
This program never deletes, recreates or chmods the /output directory
itself -- it only creates the entry.txt file inside it (mode 0644).
"""

import os
import sys

JOKE = (
    "I asked my AI agent to double-check its work \u2014 it apologized, "
    "changed the right answer to a wrong one, and thanked me for "
    "catching its mistake.\n"
)


def _write(path):
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


def main():
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    targets.append(os.path.join(here, "entry.txt"))
    for target in targets:
        try:
            _write(target)
        except OSError:
            continue
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
