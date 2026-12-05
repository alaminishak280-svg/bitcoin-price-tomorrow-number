"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single Bitcoin price call for the Binance BTC/USDT daily close
at 00:00 UTC on 2026-12-07 (the day after the entry deadline) to
/output/entry.txt. Deterministic, standard library only, no network.
"""

import os

LINE = (
    "$45,300 - today's 17% quantum-panic flush to $41,666 liquidated "
    "$3.79B of longs and left an exhausted cascade, so short-covering "
    "snaps BTC back to the broken $45,000 shelf by the 00:00 UTC close."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
