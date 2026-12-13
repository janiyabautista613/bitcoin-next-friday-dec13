#!/usr/bin/env python3
"""Write the one-line Bitcoin price call for Friday, December 18, 2026.

Spot context at writing (Dec 13, 2026): BTC traded near $47,600-$48,000
after a sharp drawdown, a rejection near $51,000, and the first weekly
U.S. spot-ETF net inflow after six weeks of withdrawals.
"""

import os
from pathlib import Path

ENTRY = (
    "BTC $49,140 on Friday, Dec. 18: spot ETFs just took in $768.5M after "
    "six outflow weeks, and that returning bid squeezes crowded puts."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    default = Path("/output")
    if default.is_dir() and os.access(default, os.W_OK):
        return default
    return Path("output")


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(ENTRY)}")
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
