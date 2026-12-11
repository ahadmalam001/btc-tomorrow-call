#!/usr/bin/env python3
"""BTC tomorrow: the sharpest one-line call.

A forecast with a number, a mechanism, and a level that can
prove it wrong. Vague calls are astrology; this one can lose,
which is what makes it a call.
"""

import os
from pathlib import Path

# The call in one line, inside the 160-character cap.
BTC_LINE = (
    "BTC closes tomorrow at $45,280: post-Fed-hike ETF outflows "
    "and extreme fear break the $46,000 support before bargain "
    "hunters step in."
)


def output_path() -> Path:
    """The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR
    redirects it for local runs."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    # No leverage, no liquidation, just a number on file
    # before the market gets its vote.
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Timestamped by submission, graded by tomorrow's close.
    target.write_text(BTC_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
