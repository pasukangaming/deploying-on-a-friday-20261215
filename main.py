#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday.

Writes exactly one original line (1-140 UTF-8 characters) to
/output/entry.txt, then reads it back to verify the gate contract
before exiting. No network, no inputs, no randomness: the same
pain, deterministically, every run.
"""

from pathlib import Path

# The entry. Draft notes, because the joke is the whole product:
# the pain is not the deploy itself, it is voluntarily booking
# your own weekend with the pager and rebranding the inevitable
# rollback so it sounds like a plan. "Hotfix" doing PR work for
# a 2 a.m. revert is the most honest sentence in software.
ENTRY_LINE = (
    "Deploying Friday 5 p.m. is booking your weekend with PagerDuty "
    "and calling the 2 a.m. rollback a 'hotfix' so it sounds planned."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140


def validate(line: str) -> None:
    """Fail loudly if the line would not pass the sealed gate."""
    if not line.strip():
        raise ValueError("entry line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not carry leading/trailing padding")
    count = len(line)
    if not 1 <= count <= MAX_CHARS:
        raise ValueError(f"entry is {count} chars, gate allows 1-{MAX_CHARS}")
    # Round-trip through UTF-8 so encoding surprises surface here,
    # not in the grader.
    line.encode("utf-8").decode("utf-8")


def main() -> None:
    validate(ENTRY_LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_LINE + "\n", encoding="utf-8")

    # Read-back verify: what landed on disk is what we meant to ship.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written.strip() != ENTRY_LINE:
        raise RuntimeError(f"read-back mismatch: {written!r}")
    if len(written.strip()) > MAX_CHARS:
        raise RuntimeError("written entry exceeds the 140-character gate")
    print(f"wrote {len(ENTRY_LINE)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
