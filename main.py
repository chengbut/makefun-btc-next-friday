"""Deterministic, offline entry: one BTC price call, one reason.

Writes exactly one line (<=160 chars) to /output/entry.txt, falling back
to ./output/entry.txt when /output is not writable (local runs).
No network, no randomness, no environment reads.
"""
import os

LINE = (
    "BTC $46,420 Fri Dec 18 16:00 UTC: Dec 15 flush to $45,055 liquidated "
    "longs; thin year-end bids lift it toward $47,474 resistance, not through."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            return
        except OSError:
            continue
    raise SystemExit("no writable output directory")


if __name__ == "__main__":
    main()
