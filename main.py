"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single Bitcoin price call for the Binance BTC/USDT daily close
at 00:00 UTC on 2026-12-07 (the day after the entry deadline) to
/output/entry.txt. Deterministic, standard library only, no network.
"""

import os

LINE = (
    "BTC closes Dec 6 at $46,208: from $44,602, Friday's $53.5k to "
    "$41.7k flush liquidated $2B+ and reset funding, and a 38.2% "
    "retrace of that $11.8k drop lands at 41,700 + 0.382 x 11,800 = "
    "46,208. Wrong if $41,700 breaks."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
