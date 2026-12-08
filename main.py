#!/usr/bin/env python3
"""The daily Solana research formula.

Writes a practical workflow formula to /output/entry.txt for
automating daily Solana research and alerting: named data sources,
the order to check them, noise-versus-signal thresholds, a weighted
score, and alert routing with dedupe and cooldown. Standard library
only, no network, no input files, deterministic: every run writes
the same bytes from any working directory.
"""

from pathlib import Path

# The formula itself: sources, check order, thresholds, routing.
FORMULA = (
    "DAILY SOLANA SCAN - run 07:00 UTC, in this order. 1) PRICE/VOL: "
    "Pyth + Jupiter: SOL 1h move >=2.5% with volume z-score >=2 vs 30d "
    "= signal; <1% = noise, log only. 2) FLOWS: DefiLlama stablecoin "
    "netflow to Solana >$25M/24h or bridge net outflow >$10M = regime "
    "flag. 3) DEX: Birdeye top-20 token volume share shifts >5pts in "
    "24h = rotation watch; exchange inflow >$500k in a top-20 token "
    "= distribution flag. 4) NETWORK: Helius: validator delinquency "
    ">2% or priority-fee p75 >3x 7d median = congestion alert. "
    "5) SOCIAL: LunarCrush mentions spike >3x 7d avg AND price "
    "confirms within 2h, else discard as noise. SCORE each signal "
    "0-100 (price 30, flows 25, DEX 20, network 15, social 10). "
    "ROUTE: score >=70 -> P1 alert now; 40-69 -> daily digest; <40 -> "
    "archive. Dedupe key = asset+signal+UTC day; cooldown 4h per key; "
    "P1 repeats only if score rises >=15. If any source is down "
    ">30min, send DATA BLIND for that layer, never guess. Sunday: "
    "grade last week's P1s hit/miss, adjust thresholds +-10% max."
)

# Output path fixed by the bounty spec (absolute, not relative to cwd).
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = FORMULA.strip()
    if not text or len(text) > 1200:
        raise ValueError("formula must be 1-1200 characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
