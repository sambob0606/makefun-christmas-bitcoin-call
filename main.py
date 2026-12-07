#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: a tight BTC outlook for Dec 25, 2026.

Writes the analysis to /output/entry.txt (also prints it to stdout).
Stdlib only, deterministic, no network access.
"""

import os

ENTRY = (
    "Bitcoin trades at $47,000 on Dec 6, 2026, after a brutal week: down 21% "
    "from its $59,959 close on Nov 29, with a Saturday washout to $40,833, "
    "the lowest since January 2024. The crash was driven by quantum-computing "
    "fears, record ETF outflows ($6.2B in November; $715.6M on Dec 3, $535.6M on Dec 4), "
    "and a Fed hike 95% priced for Dec 9, with the 10-year yield above 5%. "
    "Yet the bounce off $40,833 (+15% in a day) shows dip buyers still step "
    "in, and $3.9B of liquidations cleared leveraged longs. Into Christmas, "
    "the hike is already priced, so Dec 9 and Dec 10 CPI matter only if they "
    "surprise. Call: $49,000 on Christmas Day, range $42,000-$56,000, "
    "confidence 55%. Wrong if: ETF outflows top $1B in a week, or the Fed "
    "signals more hikes in January, or fresh quantum headlines hit."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
