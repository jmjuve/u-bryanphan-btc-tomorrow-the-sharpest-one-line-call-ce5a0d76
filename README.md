# BTC Tomorrow: The Sharpest One-Line Call

[![make.fun bounty](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/jmjuve/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/jmjuve/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

## The call

> Bitcoin closes Friday at $49,850 as the Fed's rate cut keeps spot ETF inflows chasing the $50,000 breakout.

One sentence, 107 characters, one exact level, one day, one catalyst.

## Why this call

Bitcoin ripped about 5% on Thursday 2026-12-10, reclaiming $50,000
intraday before slipping back after the Fed's rate decision, and it
still trades near $48,700 — just under the December 9 close of about
$49,342, with the day's high near $51,100. The cut is fresh, the $50,000 level is already tested,
and rate cuts are exactly what pulls flows back into spot ETFs. This
entry calls follow-through, not a fade: ETF inflows keep buying the
reclaim, and Friday closes at $49,850, just under the round number
the market is chasing.

## Grounding

- BTC/USD ~$48,700 on 2026-12-10 ~13:45 WIB, +2-5% in 24h (multiple
  venues via public price pages; Finnhub Binance BTC/USDT $48,638.72
  at 06:39 UTC).
- December 9 close ~$49,342 (Finnhub); intraday high ~$51,100.
- The Fed's rate decision landed 2026-12-10; BTC reclaimed $50,000
  intraday on the move.
- Tomorrow is Friday, 2026-12-11.

## How it works

`main.py` writes the call, exactly and with no trailing newline, to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). No network
access is needed at run time — the quote was fetched at build time
and baked in.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## Entry gate

- UTF-8 text, a single sentence, 107 characters — inside the 1–160 range.
- Not only whitespace; it is one complete call: exact price, day, catalyst.
- The price is a level, not a range, and the direction is unambiguous:
  Friday closes at $49,850, above where Thursday trades.

## License

MIT — see [LICENSE](LICENSE).
