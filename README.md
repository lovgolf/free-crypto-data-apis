# free-crypto-data-apis

A hand-checked list of **free crypto and Solana data sources**: prices, candles (OHLCV), Solana RPC, DEX and pool data, token safety checks, news and sentiment. For each one you get what it gives, whether a key is needed, the free-tier limit as written in its official docs, and the gotchas that cost me time.

![license](https://img.shields.io/badge/license-MIT-green)
![last checked](https://img.shields.io/badge/last%20checked-Dec%202026-blue)

**Last checked: Dec 2026.** Limits change often. Every row links to the official page I read, so check it before you rely on a number. Where I could not confirm a limit from official docs, the table says **check docs** instead of guessing.

Inspired by the layout of [public-apis](https://github.com/public-apis/public-apis). This list is narrower (crypto and Solana only), includes rate limits, and every line was written from scratch.

## How to read the tables

- **Key**: *No* means you can call it with nothing. *Free key* means sign-up is free but needed. *Paid key* means the useful part is paid.
- **Free limit**: what the official docs say for the free tier on the date above. "Per IP" limits are shared by everyone behind the same address, which matters on cloud servers.
- Official docs are linked in the first column.

## Prices and market data

| Source | What it gives | Key | Free limit | Notes |
|---|---|---|---|---|
| [CoinGecko API](https://docs.coingecko.com/reference/introduction) | Prices, market caps, history, OHLC, coin lists | Free Demo key (a keyless mode also exists) | Demo plan: 100 calls/min. Keyless: shared per IP, number not stated, check docs | Failed requests (4xx/5xx) count toward the limit. A Demo key only works on `api.coingecko.com`. See [rate limits](https://docs.coingecko.com/v3.0.1/reference/common-errors-rate-limit) |
| [CoinPaprika](https://docs.coinpaprika.com/api-plans) | Prices, tickers, market data for thousands of coins | No (free base URL `api.coinpaprika.com/v1/`) | 20,000 calls/month, 2,000 assets | Free tier covers a subset of assets and endpoints. Paid plans use a different base URL |
| [CoinLore](https://www.coinlore.com/cryptocurrency-data-api) | Prices and basic market data | No | No monthly quota. Keep polling to about 1 request/s | Simple but basic. Rare bursts get HTTP 429 for a moment |
| [DefiLlama](https://api-docs.defillama.com/) | DeFi TVL, token prices, stablecoins, yields | No on the free hosts | Rate limited, number not stated, check docs | Free hosts are `api.llama.fi`, `coins.llama.fi`, `stablecoins.llama.fi`, `yields.llama.fi`. A paid key uses a different host |

## Exchange market data (candles, order books, funding)

All of these need **no key** for public market data. Per-IP limits are easy to hit from shared cloud IPs.

| Source | What it gives | Key | Free limit | Notes |
|---|---|---|---|---|
| [Binance Spot](https://developers.binance.com/docs/binance-spot-api-docs/rest-api/general-api-information) | Candles, trades, order book, tickers | No (public data) | Per-IP request weight. The exact numbers are in `/api/v3/exchangeInfo` under `rateLimits`, check docs | Limits are per IP, not per key. HTTP 429 means slow down. If you keep going you get a 418 IP ban from 2 minutes up to 3 days. Heavy endpoints cost more weight |
| [Coinbase Exchange](https://docs.cdp.coinbase.com/exchange/rest-api/rate-limits) | Candles, trades, order book | No (public endpoints) | 10 requests/s per IP, bursts up to 15 | Over the limit returns 429 |
| [Kraken Spot](https://support.kraken.com/articles/206548367-what-are-the-api-rate-limits-) | Candles, trades, order book | No (public endpoints) | About 1 call/s per IP keeps you safe. Trades and OHLC are also counted per pair | Going over restricts you for a few seconds, longer if you keep calling |
| [Bybit v5](https://bybit-exchange.github.io/docs/v5/rate-limit) | Spot and perps candles, funding, tickers | No (public data) | 600 requests per 5 seconds per IP | Exceeding it gives "403, access too frequent". The limit covers all traffic to `api.bybit.com` |
| [OKX v5](https://www.okx.com/docs-v5/en/) | Spot and perps candles, funding, tickers | No (public data) | Per endpoint, check docs | Each endpoint lists its own limit in the docs |
| [Hyperliquid info API](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/rate-limits-and-user-limits) | Perp markets, candles, funding, order book | No | 1,200 weight/min per IP, shared by all REST requests | `candleSnapshot` costs extra weight per 60 candles returned. Max 30 new websocket connections per minute |

## Solana RPC and on-chain data

| Source | What it gives | Key | Free limit | Notes |
|---|---|---|---|---|
| [Solana public RPC](https://solana.com/docs/references/clusters) | Raw chain reads: accounts, balances, transactions | No | Per IP: 100 requests/10 s total, 40 requests/10 s for one method, 40 connections, 100 MB per 30 s | Solana says public limits can change and it is not for production use. Fine for learning and light scripts |
| [Helius](https://docs.helius.dev/billing/rate-limits) | RPC, parsed transactions, token and NFT data (DAS) | Free key | Free plan: 10 RPC requests/s, 2 requests/s for DAS and enhanced APIs, 1M credits/month | Different calls cost different credits. [Plans](https://docs.helius.dev/billing/plans-and-rate-limits) |
| [Alchemy](https://www.alchemy.com/pricing) | RPC and node access for Solana and other chains | Free key | Pricing page lists 15 requests/s and 30M compute units/month on Free. Solana method costs: check docs | Each method has a different compute-unit cost |
| [Solscan API](https://solscan.io/apis/pricing) | Explorer data: transfers, token holders, account history | Key | Check docs | Plans and limits are listed on the pricing page |

## DEX, pool and token data

| Source | What it gives | Key | Free limit | Notes |
|---|---|---|---|---|
| [DexScreener API](https://docs.dexscreener.com/api/reference) | Pairs, pools, prices, liquidity, volume, new token profiles | No | 60 requests/min on token profile and boost endpoints, 300 requests/min on the pair endpoint. Check each endpoint | No historical candles in the endpoints I read. Volume and liquidity are self-reported by pools, so read them with care |
| [GeckoTerminal data (in the CoinGecko API)](https://docs.coingecko.com/reference/introduction) | DEX pools, trending pools, pool OHLCV across many chains | Free Demo key | Shares the CoinGecko Demo plan: 100 calls/min | The old keyless GeckoTerminal address: check docs. Coverage of tiny new pools varies |
| [Jupiter API](https://dev.jup.ag/docs/api-setup) | Swap quotes, token prices, token lists on Solana | Optional | Keyless: 0.5 requests/s. Free key: 1 request/s | Keyless is only for testing. Pass a key in the `x-api-key` header |
| [Birdeye Data](https://docs.birdeye.so/docs/rate-limiting) | Token prices, history, trades, holders | Free key | Standard (free) plan: 1 request/s, 3 endpoints only | Limit is per account, not per endpoint. Most endpoints need a paid plan |

## Bitcoin, Ethereum and DeFi protocol data

| Source | What it gives | Key | Free limit | Notes |
|---|---|---|---|---|
| [mempool.space API](https://mempool.space/docs/api/rest) | Bitcoin blocks, transactions, addresses, mempool and recommended fees | No | Not stated, check docs | Open-source Bitcoin explorer. The REST API lives under `mempool.space/api`. Checked 2026-12-19 |
| [Ethplorer API](https://github.com/EverexIO/Ethplorer/wiki/Ethplorer-API) | Ethereum token info, top token holders, address and token history | Shared free key | `freekey`: 2 requests/s, 20/min, 100/hour, 1,000 per 24 hours, 3,000/week | Pass `apiKey=freekey`. The shared key is meant for development, not production. A free personal key is available after sign-up. Checked 2026-12-19 |
| [Morpho Read API](https://docs.morpho.org/api/) | Morpho vaults, lending markets, oracles, tokens and chains | No (public Read API at `api.morpho.org`) | 750 requests/min per IP. Heavy abuse (834 requests/10 min per IP) gets a 7-day block | Use the REST Read API. The older Morpho GraphQL API shuts down on 31 Jan 2027. The Action API needs a key. Checked 2026-12-19 |
| [growthepie API](https://docs.growthepie.com/api-reference/api) | Ethereum and L2 activity metrics: transaction counts, active addresses, fees, revenue | No | Guidance: no more than 10 calls/min | Served as JSON files under `api.growthepie.com`. Data is under CC BY 4.0: credit the source, and commercial use is allowed. Preferred credit: "Source: growthepie, https://www.growthepie.com". Checked 2026-12-19 |

## Token safety

Safety tools flag risks, they do not prove a token is safe or a scam. Established coins can get flagged too.

| Source | What it gives | Key | Free limit | Notes |
|---|---|---|---|---|
| [RugCheck API](https://rugcheck.xyz/api) | Risk reports for Solana tokens (authorities, holders, liquidity) | Check docs | Free tier: 3 requests/s, single reports only, cached results only | Bulk reports and fresh reports are paid |
| [GoPlus Security API](https://docs.gopluslabs.io/reference/support) | Token, address and contract risk checks on many chains | Check docs | 30 calls/min on the free API | Contact them for a token with a higher limit |

See also [awesome-solana-token-safety](https://github.com/lovgolf/awesome-solana-token-safety) for how to use these checks together.

## News, sentiment and macro

| Source | What it gives | Key | Free limit | Notes |
|---|---|---|---|---|
| [Alternative.me Fear & Greed](https://alternative.me/crypto/fear-and-greed-index/) | Daily Bitcoin Fear & Greed index, with history | No | Not stated, check docs | It is a Bitcoin-based index. You must credit the source next to any display of the data |
| [CryptoPanic](https://cryptopanic.com/developers/api/) | Aggregated crypto news with votes | Free key | Depends on plan: a per-second limit and a monthly cap, check docs | Over the limit returns 403 or 429 |
| [FRED](https://fred.stlouisfed.org/docs/api/fred/v2/api_key.html) | US macro series: rates, inflation, dollar index and more | Free key | Check docs | Useful for the "Fed and dollar" side of crypto |

## Habits that save you from bans

- **Cache.** Store what you fetched and reuse it. Most "I got blocked" stories are the same call repeated.
- **Back off on 429.** Wait for the `Retry-After` header if one is sent. Retrying faster is how short blocks become long bans.
- **Know your IP.** Cloud and shared IPs hit per-IP limits faster than your home connection.
- **Prices disagree.** Different sources show slightly different prices and volumes. Pick one per job and say which.
- **Keep keys out of code.** Use environment variables and never commit a key.

## Limits of this list

- It is a snapshot. Limits, plans and endpoints change without notice, so the official docs always win.
- Only free tiers are described. "Free" can include shared quotas, delays, or reduced coverage.
- A source being listed is not an endorsement of its data quality. Check data before trading on it.

## Not financial advice

Data lists for education and research only. **Not financial advice.** No profit is promised or implied. Free data can be delayed, wrong or missing, so verify before relying on it.

## Check the links

A small script checks that every link in this README still answers. It uses only the Python standard library and no network keys.

```bash
python scripts/check_links.py README.md
```

It reports dead links (404/410 or no answer). Sites that block scripts (HTTP 403/429) are listed as warnings, not failures.

## Contributing

Spotted a changed limit or a dead link? Open an issue or pull request.

1. Link the **official docs page** that shows the limit, and put the date you checked it in the PR.
2. Write in your own words. Do not paste text from docs or from other lists.
3. If you cannot confirm a number, write **check docs**.
4. Free tiers only, no referral links, no API keys or secrets.
5. Keep one source per row, with the same columns as the tables above.

## Credits

Layout inspired by [public-apis](https://github.com/public-apis/public-apis). Related tools by the same author: [honest-crypto-backtester](https://github.com/lovgolf/honest-crypto-backtester), [build-your-own-honest-backtester](https://github.com/lovgolf/build-your-own-honest-backtester), [solana-token-safety-check](https://github.com/lovgolf/solana-token-safety-check).

## License

MIT, see [LICENSE](LICENSE).
