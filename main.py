#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Deterministic: the line is a constant, no time,
no randomness, no network, no file reads. Runs from any working
directory; /bot is read-only in the sandbox, so nothing is written
next to this script.

Why this line won the internal 24-candidate shootout (see
candidates.md): it names a chain (Ethereum) and a cost (gas) that
anyone can verify on-chain, it commits to an exact, checkable
comparison (agent gas > all human gas combined), and its twist
lands on the reader - the chain humans built ends up pricing
humans out. It stays clear of the two cliches every other entry
will write ("agents pay with stablecoins", "agents trade for
humans") and of legally incoherent or implausible claims (taxed
wallets, agents buying power plants).

Verified 2026-12-08: two runs to different MAKEFUN_OUTPUT_DIRs
produce byte-identical entry.txt (129 bytes incl. newline, 128
chars, one line); a read-only /bot simulation run from cwd=/ also
passes and matches.
"""

import os
import sys

# The final line. 128 characters, one line, UTF-8.
PREDICTION = (
    "In 2027, AI agents will pay more Ethereum gas than all human "
    "users combined, and humans will be priced off the chain they built."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Single line, trailing newline only; no extra whitespace.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PREDICTION + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
