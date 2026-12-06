#!/usr/bin/env python3
"""Bitcoin closing price call for 7 December 2026.

Writes one exact Bitcoin price in USD for the Binance BTC/USDT daily close
on 7 December 2026, plus one sentence of concrete reasoning, to
/output/entry.txt. The text is 1-240 UTF-8 characters, as the gate requires.

The call, derived 6 December 2026 from the live Binance BTC/USDT daily
candles (Finnhub/Binance feed, 6 Dec 01:52 UTC):

  * 5 Dec 2026: open $45,500, high $45,937.50, low $43,060.15, close $45,028.17
  * 6 Dec 2026 (intraday): low $40,832.87, price ~$43,360, Fear & Greed 8
    (extreme fear), 24h volume ~$87B -- a capitulation flush.

  The 6 December wick low of $40,832.87 is the capitulation low. The bounce
  off it retraces half of the $45,937.50 -> $40,832.87 drop:

      ($45,937.50 + $40,832.87) / 2 = $43,385.19  ->  $43,385

  So the 7 December daily close is called at the 50% retracement of that
  swing: the bounce stalls exactly there as weekend sellers reload into
  the level. The number follows from the mechanism named in the sentence,
  and every level in it is checkable on the Binance BTC/USDT daily chart.

No network access is needed at run time: the call was derived before the
run and is written verbatim, so the program is deterministic in the
grader's offline sandbox.
"""

import os

ENTRY = (
    "Bitcoin closes 7 December at $43,385: the bounce from the $40,832 "
    "capitulation low retraces exactly half the $45,937-$40,832 drop, "
    "stalling at the 50% retracement as weekend sellers reload."
)


def main() -> None:
    text = ENTRY.strip()
    encoded = text.encode("utf-8")
    if not (1 <= len(encoded) <= 240):
        raise ValueError(
            f"entry must be 1-240 UTF-8 characters, got {len(encoded)}"
        )
    if not text or text.isspace():
        raise ValueError("entry must not be only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
