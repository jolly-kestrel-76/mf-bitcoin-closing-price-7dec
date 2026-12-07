#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December entry: one exact price call plus
one sentence of concrete reasoning, written to /output/entry.txt.

Grounding (Coinbase spot, 2026-12-07 09:31 UTC): BTC $48,414. The rally
ran from a 24h-ago close of $44,909 through today's $44,546 low to a
$48,737 high, with steady higher highs and higher lows on strong volume.
The call extends that climb toward the $50,000 magnet and stalls just
under it as profit-taking caps the close.
"""
import os

CALL = (
    "$49,850, because Bitcoin's climb from $44,546 to $48,737 on heavy "
    "hourly volume extends toward the $50,000 magnet and stalls just "
    "under it as profit-taking caps the close."
)


def main() -> None:
    text = CALL.strip()
    # Gate self-check: UTF-8, 1-240 chars, non-blank, exactly one price
    # and one sentence of reasoning.
    assert 1 <= len(text) <= 240, f"entry is {len(text)} chars, must be 1-240"
    assert text.strip(), "entry must not be only whitespace"
    assert text.count("$") == 4, "entry must name the price and its levels"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
