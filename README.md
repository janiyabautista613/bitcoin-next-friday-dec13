# Bitcoin Next Friday: One Number, One Reason

[![make.fun competition](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/competitions/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/janiyabautista613/bitcoin-next-friday-dec13/rank.svg)](https://make.fun/competitions/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/janiyabautista613/bitcoin-next-friday-dec13/reward.svg)](https://make.fun/competitions/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

One exact Bitcoin USD call for Friday, December 18, 2026, with the single
market reason behind it. `main.py` writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`), inside
the competition's 1–160 character gate.

## Why this number

On December 13, 2026, BTC traded around $47,600–$48,000 after a deep
drawdown and a rejection near $51,000 following the Federal Reserve's
December 9 hike. Against that backdrop, U.S. spot Bitcoin ETFs recorded
about $768.5 million of net inflows from Monday to Thursday of the prior
week — their first inflow week after six weeks of withdrawals — while
options positioning stayed heavily skewed toward downside puts.

Candidate calls considered:

- **$46,840** — put-heavy December 18 options expiry drags price lower.
- **$47,340** — the range holds as the ETF bid offsets a hawkish Fed.
- **$49,140** — the returning ETF bid squeezes crowded put positioning.
- **$45,910** — year-end selling breaks support.

The $49,140 call won the polish round: it is a modest, checkable move from
spot (not a moonshot past the $51,000 rejection), and its reason is one
concrete, dated flow with a clear positioning mechanism — a returning
institutional bid meeting crowded downside protection.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
