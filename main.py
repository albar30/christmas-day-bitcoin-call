#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — writes one short BTC forecast to /output/entry.txt.

Entry for make.fun bounty u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.
No network, no arguments: the program writes a fixed analysis (793 characters)
ending with a concrete Christmas Day 2026 price call.
"""

import os

ENTRY = (
    "Bitcoin trades near $48,000 on 7 December, up 18% from Saturday's $40,833 low "
    "but 62% below October's $126,080 high after nine straight weekly falls. "
    "The bounce is short-covering, not spot buying: US spot ETFs bled $1.8bn last "
    "week, the second-largest weekly outflow, IBIT losing $1.54bn, and the Coinbase "
    "premium negative since 28 November. Funding is negative at -0.011% per 8 hours "
    "while open interest fell 23% from 2 to 5 December; leverage is washed out and "
    "the daily RSI at 27 is deeply oversold. The Fed is priced to hike 25bp on 9 "
    "December. Assumes the hike is priced in and ETF bleeding slows; post-halving "
    "supply is near 450 BTC a day. Call: $52,000 on Christmas Day 2026, range "
    "$44,000-$58,000, 55% confidence. Wrong if ETFs bleed another $1bn in a week "
    "or BTC closes under $40,800."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
