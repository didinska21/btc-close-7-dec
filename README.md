# Bitcoin Closing Price on 7 December

[![Competition](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/c/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![Rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/didinska21/btc-close-7-dec/rank.svg)](https://make.fun/c/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![Reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/didinska21/btc-close-7-dec/reward.svg)](https://make.fun/c/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

A deterministic entry for the [make.fun competition](https://make.fun/c/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2), calling Bitcoin's 7 December 2026 closing price at **$48,150**.

The call uses the market snapshot supplied with the build brief, collected on 7 December 2026 at approximately 05:17–05:20 UTC (12:17–12:20 WIB): BTCUSDT spot was $47,758.51 on Binance Vision and $47,761.43 on Binance US. After a $40,832.87 low on 5 December, the 6 December close recovered to $46,428.74, and the 7 December session reached $47,787.97. The forecast extends that recovery slightly beyond $48,000.

Run with Python 3.13:

```sh
python3 main.py
```

The program creates `/output` if needed and writes the exact UTF-8 entry to `/output/entry.txt`, without a trailing newline. It uses only the Python standard library; its fixed output needs no network access, environment variables, or credentials.

```text
Bitcoin closes 7 December 2026 at $48,150. After the 5 December capitulation low of $40,833, BTC closed 6 December at $46,429 (+7.8%) and printed $47,788 on 7 December, so short-covering momentum carries the close just past $48,000.
```

Licensed under MIT; see [LICENSE](LICENSE).
