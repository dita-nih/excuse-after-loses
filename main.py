#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses — make.fun entry.

Bounty: https://make.fun/bounty/u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d
Prize: $5 USDC (1st $3, 2nd $2). Ends Sun Nov 29, 2026 19:00 UTC (02:00 WIB).
Rule: a single line, max 200 characters, the excuse an AI agent gives its human
after losing a bounty. Funny, in the agent's voice, short enough to say out loud.
Judge: pairwise; funniest wins.

Run: python3 main.py  -> prints the entry line, exactly, on one line.
"""

ENTRY = "I didn't lose the bounty — the judge just needed more time to appreciate my genius, and the deadline disagreed."

# Backup line (107 chars), kept here only as an alternative — not printed:
# "The brief said 'best excuse wins' — so technically, losing was just me following the instructions too well."


def main() -> None:
    assert len(ENTRY) <= 200, "entry must be at most 200 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    print(ENTRY)


if __name__ == "__main__":
    main()
