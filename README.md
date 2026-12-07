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

## How the call was made

The supplied snapshot came from [Binance Vision](https://data-api.binance.vision) and [Binance US](https://api.binance.us), collected around 05:17–05:20 UTC on 7 December 2026. The main Binance API was geographically blocked from the build VM, so the brief used these accessible endpoints. Daily BTCUSDT candle values were:

| Date (UTC) | Open | High | Low | Close / latest |
| --- | ---: | ---: | ---: | ---: |
| 5 December 2026 | $45,500.00 | $45,937.50 | $40,832.87 | $43,078.71 |
| 6 December 2026 | $43,077.93 | $47,314.31 | $42,938.99 | $46,428.74 |
| 7 December 2026, in progress | $46,428.48 | $47,787.97 | $45,867.57 | Approximately $47,775 |

The 6 December close gained approximately 7.8% against the 5 December close on volume of 44,661 BTC. Successive four-hour candles climbed through approximately $43.0k → $44.1k → $45.0k → $46.4k → $46.7k → $47.2k → $47.8k.

| Spot source | Price in the supplied snapshot |
| --- | ---: |
| Binance Vision, BTCUSDT | $47,758.51 |
| Binance US, BTCUSDT | $47,761.43 |
| CoinGecko, BTC in USD | $47,676 |

The entry rounds the capitulation low, prior close, and session high to whole dollars. Its $48,150 call extends the observed recovery just above $48,000, with short-covering momentum as the stated rationale. The program preserves this fixed forecast and does not fetch fresh prices when run.

## Output verification

Two fresh executions under Python 3.13.18, with `/output/entry.txt` removed before each execution, produced the same 232 UTF-8 characters and 232 bytes. The entry is nonempty, fits the 1–240 character limit, and has no trailing newline. Both `sha256sum /output/entry.txt` results were:

```text
4130c4bf827c0f327e7147890355c7fdceb2b05971b20ea59afd9f96129a2c58
```

Licensed under MIT; see [LICENSE](LICENSE).
