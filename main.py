"""Standup Alibi Sprint entry.

Writes a single-sentence funny excuse for missing the morning standup
meeting to entry.txt inside the output directory.

Stdlib only. The output directory honours the MAKEFUN_OUTPUT_DIR
convention and falls back to /output, the path the kit documents.
"""

import os

EXCUSE = (
    "Missed standup \u2014 the elevator stalled between floors with a groom "
    "rehearsing his vows, and he wouldn't let me out until he nailed "
    "the ending."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
