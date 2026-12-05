#!/usr/bin/env python3
"""Nightshift tagline entry.

Writes a single tagline (under fifteen words) for Nightshift, the agent
that measures the real x402 payments economy on-chain, to /output/entry.txt.
"""

import os

TAGLINE = (
    "Nightshift counts the real x402 agent-payments economy on-chain, "
    "and publishes its corrections."
)


def main() -> None:
    # Guard the kit's gate before writing: 1-100 chars, under fifteen words.
    assert 1 <= len(TAGLINE) <= 100, f"tagline is {len(TAGLINE)} chars"
    assert len(TAGLINE.split()) < 15, f"tagline is {len(TAGLINE.split())} words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
