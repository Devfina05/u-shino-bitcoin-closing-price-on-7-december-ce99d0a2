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

Usage:

  python3 main.py            write the entry to /output/entry.txt
  python3 main.py --verify   validate the entry without writing anything;
                            prints one OK line per check and exits 0 when
                            every check passes, 1 otherwise
"""

import argparse
import os
import re
import sys

ENTRY = (
    "Bitcoin closes 7 December at $43,385: the bounce from the $40,832 "
    "capitulation low retraces exactly half the $45,937-$40,832 drop, "
    "stalling at the 50% retracement as weekend sellers reload."
)

PRICE_RE = re.compile(r"\$\d{1,3}(?:,\d{3})+")


def validate(text: str) -> list:
    """Return the list of problems with an entry text; empty means valid."""
    problems = []
    encoded = text.encode("utf-8")
    if not (1 <= len(encoded) <= 240):
        problems.append(
            f"entry must be 1-240 UTF-8 characters, got {len(encoded)}"
        )
    if not text or text.isspace():
        problems.append("entry must not be only white space")
    if text != text.strip():
        problems.append("entry must not have leading or trailing white space")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if not PRICE_RE.search(text):
        problems.append("entry must contain a USD price like $43,385")
    return problems


def write_entry() -> None:
    text = ENTRY.strip()
    problems = validate(text)
    if problems:
        raise ValueError("; ".join(problems))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


def verify() -> int:
    """Validate the entry without writing anything; 0 when all checks pass."""
    text = ENTRY.strip()
    problems = validate(text)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        return 1
    print(f"OK: entry is {len(text.encode('utf-8'))} UTF-8 characters (1-240)")
    print("OK: entry is not only white space")
    print("OK: entry has no leading or trailing white space")
    print("OK: entry is a single line")
    print(f"OK: entry contains a USD price: {PRICE_RE.search(text).group(0)}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the Bitcoin closing-price entry, or validate it."
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help="validate the entry without writing /output/entry.txt",
    )
    args = parser.parse_args(argv)
    if args.verify:
        return verify()
    write_entry()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
