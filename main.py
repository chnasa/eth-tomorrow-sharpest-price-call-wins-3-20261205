#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""ETH Tomorrow: Sharpest Price Call Wins $3 — make.fun bounty entry.

Writes one forecast text (281 characters, two sentences) to
/output/entry.txt: a specific ETH/USD price for tomorrow Dec 6, 2026,
plus the reasoning behind that number and what would prove it wrong.

The forecast text below is the winner of a 16-variant pairwise
tournament (see tournament/ in the bounty folder). Judge availability
was poor on the night of 5 Dec 2026: GLM did not run (OpenRouter 402,
credits exhausted, 0/32 calls decided); the pre-authorized fallback
Groq + Cohere decided only 1 of 64 votes across two full runs (both
429 rate-limited otherwise) — Groq picked v12 over v10; a Gemini
tie-break also failed with 429. Champion v12 is therefore the only
variant with a decided win, and it goes to the absolute panel as the
tournament winner, with this thin record stated plainly.

Evidence path to the number $1,410 (market data, 5 Dec 2026 ~23:35 WIB):
  - ETH $1,292.61 (Finnhub/Binance 16:25 UTC), 24h range $1,243.20 to
    $1,564.19, -17.15% on the day; 4 Dec close $1,414.43, 4 Dec low
    $1,300, 5 Dec low $1,243.20 (lowest since Jan 2023).
  - BTC $42,493.65 (Finnhub/Binance 16:25 UTC), -16.72%; 4 Dec low
    $42,000, 4 Dec close $45,500 — Bitcoin leads, ETH follows its beta.
  - Record $3.76 billion of crypto liquidations on 4 Dec flushed the
    market; spot ETH ETFs bled $155.3 million on 3 Dec and $70 million
    on 4 Dec, 12 straight outflow days.
  - November payrolls printed -6,000 vs +90,000 expected (4 Dec),
    taking a 50bp Fed hike off the table ahead of the 8-9 Dec meeting.
  - $1,410 sits just under Friday's $1,414.43 close: the beta
    retracement target as Bitcoin holds above $42,000.
  - Wrong if Bitcoin breaks below $42,000, which would drag ETH
    through the $1,243 low instead.

Deterministic: no input, no clock, no randomness — the same bytes on
every run.
"""

import os

ENTRY = (
    "ETH trades at $1,410 tomorrow Dec 6 as Bitcoin stabilizes above "
    "its $42,000 low and ETH, which fell 17% in a day on Bitcoin's "
    "move, retraces the same beta back toward Friday's $1,414 close. "
    "Wrong if Bitcoin breaks below $42,000, which would drag ETH "
    "through the $1,243 low instead."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
