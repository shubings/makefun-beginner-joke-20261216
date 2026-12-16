"""One-Liner Laughs entry: a single funny excuse, written deterministically.

The program writes the entry line to entry.txt inside
$MAKEFUN_OUTPUT_DIR when that variable is set, otherwise to
/output/entry.txt, and falls back to ./entry.txt if needed.
Stdlib only, no randomness, no network.
"""

import os
from pathlib import Path

# The joke: a GPS that keeps "recalculating" reframed, in the final
# phrase, as a couple working through their problems in therapy.
# One sentence, light humour, twist saved for the last words.
ENTRY_LINE = (
    "Sorry I'm late — my GPS said “recalculating” so many times "
    "I thought we were in couples therapy."
)


def candidate_paths():
    """Yield output locations in order of preference."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        yield Path(configured) / "entry.txt"
    yield Path("/output/entry.txt")
    yield Path("./entry.txt")


def main() -> None:
    payload = ENTRY_LINE + "\n"
    last_error = None
    for target in candidate_paths():
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(payload, encoding="utf-8")
            return
        except OSError as error:  # try the next location
            last_error = error
    raise OSError("could not write entry.txt anywhere") from last_error


if __name__ == "__main__":
    main()
