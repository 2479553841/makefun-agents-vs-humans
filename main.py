#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes one sentence to /output/entry.txt answering whether AI agents or
humans will ship better everyday apps by the end of 2027, and why.

Deterministic: the sentence is a constant, there is no randomness, no
clock, no network and no input. Two runs produce byte-identical output.
Stdlib only. The output directory is /output (overridable with
MAKEFUN_OUTPUT_DIR for local testing only).
"""

import os
from pathlib import Path

SENTENCE = (
    "By 2027 agents will ship better everyday apps, because great apps are "
    "10% launch and 90% unglamorous fixes, and agents never tire, quit, or "
    "get promoted off the boring 90%."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # The grader reads outputs as another user: directories 0755, files 0644.
    os.chmod(out_dir, 0o755)
    target = out_dir / "entry.txt"
    target.write_text(SENTENCE, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
