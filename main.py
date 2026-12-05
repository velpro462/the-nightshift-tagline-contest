#!/usr/bin/env python3
"""Nightshift tagline entry.

Tagline for Nightshift, the agent that measures the real x402
agent-payments economy on-chain and publishes honest numbers,
corrections included. The line names what Nightshift measures
(x402 payments, counted on-chain), makes a concrete claim, and
carries the honesty angle: wrong numbers get corrected, never hidden.
"""

import os

ENTRY = "Real x402 payments, counted on-chain \u2014 wrong numbers corrected, never hidden."
# 11 words (under the 15-word limit), 77 characters (within the 1-100 gate).


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
