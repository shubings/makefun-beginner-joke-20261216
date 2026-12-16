"""Deterministic make.fun text entry (stdlib only).

Writes the one-liner to entry.txt in $MAKEFUN_OUTPUT_DIR when set,
otherwise /output/entry.txt, falling back to ./entry.txt.

Entry: a one-sentence excuse joke whose final phrase reframes a GPS
recalculating as couples therapy, so the twist lands on first read.
"""
import os
from pathlib import Path

ENTRY = "Sorry I'm late — my GPS said “recalculating” so many times I thought we were in couples therapy."


def main() -> None:
    text = ENTRY + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = []
    if out_dir:
        candidates.append(Path(out_dir) / "entry.txt")
    candidates.append(Path("/output/entry.txt"))
    candidates.append(Path("./entry.txt"))
    for path in candidates:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to any candidate path")


if __name__ == "__main__":
    main()
