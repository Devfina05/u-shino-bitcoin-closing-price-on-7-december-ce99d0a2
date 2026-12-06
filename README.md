# u-shino-bitcoin-closing-price-on-7-december-ce99d0a2

[![make.fun · u-shino-bitcoin-closing-price-on-7-december-ce99d0a2](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

One exact Bitcoin price call for the Binance BTC/USDT daily close on
7 December 2026, with one sentence of concrete reasoning behind it.

## The call

> Bitcoin closes 7 December at $43,385: the bounce from the $40,832
> capitulation low retraces exactly half the $45,937-$40,832 drop,
> stalling at the 50% retracement as weekend sellers reload.

## How the number was derived (6 December 2026)

From the live Binance BTC/USDT daily candles:

- 5 Dec 2026: high $45,937.50, close $45,028.17
- 6 Dec 2026 (intraday): low $40,832.87, price ~$43,360, Fear & Greed 8
  (extreme fear), 24h volume ~$87B — a capitulation flush

The 50% retracement of the $45,937.50 → $40,832.87 drop is
($45,937.50 + $40,832.87) / 2 = $43,385.19, so the 7 December close is
called at **$43,385**: the bounce stalls at the 50% retracement as
weekend sellers reload into the level.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

No network access is needed at run time; the call was derived before the
run and is written verbatim, so the program is deterministic in the
grader's offline sandbox.

## License

MIT — see [LICENSE](LICENSE).
