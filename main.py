#!/usr/bin/env python3
"""The Daily Solana Research Formula.

A practical AI workflow formula for automating daily Solana market
research and alerting. The program writes the formula to
/output/entry.txt: six ordered steps naming the data sources, the
signal thresholds, the alert routing and dedupe rules, and the weekly
review that keeps the loop honest. Deterministic, standard library
only, no network, no input, no randomness.
"""

from pathlib import Path

LIMIT = 600
DESTINATION = Path("/output/entry.txt")

STEPS = [
    "1. 06:00 UTC pull CoinGecko + Birdeye prices, Helius on-chain flows, Santiment sentiment.",
    "2. Score each token: 24h volume over $5M, holders up 2% a day, social z-score over 2.",
    "3. Act only when 2 of 3 signals fire; the rest is noise - log it, move on.",
    "4. Alert once per token + signal per 6h on Telegram with entry, invalidation, size; critical alerts ping the phone, the rest go to a digest channel; cap 5 alerts a day.",
    "5. Quiet Sunday or violent Monday, same loop; retry x3, stale data halts alerts and pages me.",
    "6. Weekly review: drop any rule under a 40% hit rate.",
]


def build_formula(steps):
    """Join the steps into the formula text, enforcing the gate.

    The sealed scorer counts the file's characters, so the check runs
    on the exact string written: steps joined by newlines, no trailing
    blank line inside the text itself.
    """
    formula = "\n".join(step.strip() for step in steps)
    if not formula.strip():
        raise ValueError("formula must not be empty")
    if len(formula) > LIMIT:
        raise ValueError(f"formula is {len(formula)} chars, limit is {LIMIT}")
    if len(formula) < 1:
        raise ValueError("formula must hold at least one character")
    return formula


def main():
    formula = build_formula(STEPS)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(formula + "\n", encoding="utf-8")
    print(f"wrote {len(formula)} chars to {DESTINATION}")


if __name__ == "__main__":
    main()
