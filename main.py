#!/usr/bin/env python3
"""Funniest One-Line Alarm Clock Review — writes entry.txt (1-140 chars)."""
import os

# Fallback text is embedded here (mandatory): the entry must be
# reproducible from main.py alone, with no other input files.
ENTRY = (
    "Verified purchase: missed its tiny PM dot setting 6:30, so it "
    "woke me on time for dinner \u2014 Dana had flown to Denver without me at noon."
)


def main() -> int:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, len(text)
    assert "\n" not in text and text
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets += ["/output/entry.txt", "output/entry.txt", "entry.txt"]
    # De-duplicate while preserving priority order; every write is
    # best-effort so an unwritable target never crashes the run.
    targets = list(dict.fromkeys(targets))
    for path in targets:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text + "\n")
        except Exception:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
