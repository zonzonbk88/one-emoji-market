#!/usr/bin/env python3
"""One Emoji for the Market Today — writes exactly one emoji to /output/entry.txt."""

import os

EMOJI = "\U0001F9FB"  # 🧻 roll of paper: 06/12 was a liquidation flush
# (BTC ~$41,500, leveraged longs wiped out) — toilet paper is what you
# reach for after a flush. Beats generic chart/blood picks: it names today.

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EMOJI)

if __name__ == "__main__":
    main()
