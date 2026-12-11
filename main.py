# BTC Tomorrow: The Sharpest One-Line Call
#
# Entry program for the make.fun bounty "BTC Tomorrow: The Sharpest One-Line Call"
# (u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76).
#
# What it does: it writes one line (at most 160 characters) to
# /output/entry.txt, exactly as the bounty asks. The house judge
# compares that line against other entries two at a time.
#
# Standard library only, no network, deterministic: the same line
# every run.

import os

# The one line (133 characters, inside the 1-160 gate).
LINE = 'BTC closes tomorrow at $45,280: post-Fed-hike ETF outflows and extreme fear break the $46,000 support before bargain hunters step in.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
