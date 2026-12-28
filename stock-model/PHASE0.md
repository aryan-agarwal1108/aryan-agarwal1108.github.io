# Phase 0: data feasibility

**Verdict: do not train yet.** Free data cannot build a universe that includes dead companies. A source that covers delisted stocks is needed first.

## Sources tested (28 Dec 2026)

| Source | Result |
|---|---|
| Alpha Vantage connector | Free key: 25 requests/day, 1/second. Full daily and adjusted daily history are premium. Weekly adjusted is free with full history. |
| Yahoo chart API | Unofficial. Daily history from 2010 at about 8 tickers/second. Almost no dead companies. |
| SEC `data.sec.gov` | Works. Share counts are usable from about mid-2011. |
| SEC `www.sec.gov` (filing indexes, ticker map) | Refused: it requires a contact email in the request header. |
| FRED | Needs a free API key. |

Download time: about 13 minutes for all 6,178 current stocks on Yahoo. On the free Alpha Vantage key, roughly 10,500 live and dead stocks would take over 400 days, weekly bars only. At its 75/minute paid tier, about 2.5 hours per endpoint.

## Why the free universe fails

- Of 120 sampled dead common stocks, Yahoo had history from before delisting for 13 (11%). For 11 more the ticker now belongs to another company.
- Of 665 common stocks in an Alpha Vantage 2016-06-30 list sample (tickers A to BPF), 57% are still listed as active. That is probably too high, because the active list still contains dead tickers (MGTA, IIVI, KLG).
- Of SEC filers in early 2016, 44% still filed in 2026. This includes unlisted companies.
- Alpha Vantage's lists are not true snapshots: the 2016 list shows Yahoo as AABA/Altaba, a 2017 name. American Addiction Centers (AAC) is absent from the delisted list; a later SPAC with the same ticker is there instead. Listed delistings are sparse before about 2014.
- Real bad ticks exist: AMR has a weekly high of $110.05 in August 2003 while trading near $11. The label code filters these.

## Base rate: SURVIVORS ONLY, provisional

Random 2,027 of today's 6,178 listed common stocks; 1,131 were ever eligible; 650,073 stock-days, July 2010 to November 2026. Intervals: 95% block bootstrap by calendar quarter.

| Within 21 trading days | Rate | 95% CI |
|---|---|---|
| High touches 2x entry (primary label) | 1.55% | 1.14 to 1.97 |
| Day-21 close at 2x or more (secondary) | 0.55% | 0.40 to 0.69 |
| Low touches -50% | 1.93% | 1.44 to 2.55 |

Only 35% of stocks that touched 2x were still there on day 21. The 650,073 rows contain only 1,116 separate doubling episodes, which is the real sample size.

| Year | Stock-days | Touch 2x % | Close 2x % | Touch -50% % | Episodes |
|---|---|---|---|---|---|
| 2010 (H2) | 9,899 | 0.40 | 0.12 | 0.02 | 4 |
| 2011 | 20,800 | 0.28 | 0.08 | 0.45 | 6 |
| 2012 | 20,668 | 0.03 | 0.00 | 0.45 | 1 |
| 2013 | 19,448 | 0.93 | 0.41 | 0.28 | 14 |
| 2014 | 20,190 | 0.43 | 0.14 | 0.87 | 9 |
| 2015 | 22,952 | 0.30 | 0.09 | 0.95 | 9 |
| 2016 | 24,321 | 0.42 | 0.08 | 0.62 | 15 |
| 2017 | 23,437 | 0.74 | 0.29 | 0.49 | 22 |
| 2018 | 25,541 | 0.35 | 0.09 | 1.21 | 15 |
| 2019 | 31,188 | 0.56 | 0.23 | 1.19 | 20 |
| 2020 | 49,740 | 3.67 | 1.32 | 4.47 | 237 |
| 2021 | 53,941 | 2.34 | 0.61 | 1.30 | 102 |
| 2022 | 54,943 | 1.02 | 0.42 | 1.96 | 75 |
| 2023 | 58,879 | 1.26 | 0.45 | 1.85 | 96 |
| 2024 | 65,161 | 2.42 | 0.91 | 1.95 | 145 |
| 2025 | 77,323 | 2.45 | 0.93 | 2.73 | 205 |
| 2026 | 71,642 | 1.68 | 0.58 | 3.50 | 141 |

| Unadjusted price | Touch 2x % | Touch -50% % | Mean return % | Median return % |
|---|---|---|---|---|
| $0.50 to 1 | 6.60 | 7.81 | -0.89 | -7.32 |
| $1 to 2 | 3.74 | 3.49 | 1.34 | -3.48 |
| $2 to 5 | 1.78 | 2.22 | 0.36 | -1.75 |
| $5 to 10 | 0.72 | 1.15 | 0.87 | -0.20 |

| Market cap | Touch 2x % | Touch -50% % | Mean return % | Median return % |
|---|---|---|---|---|
| under $50M | 6.34 | 8.69 | -4.32 | -10.08 |
| $50M to 150M | 2.62 | 2.88 | 0.95 | -2.86 |
| $150M to 300M | 1.45 | 1.36 | 1.88 | -0.80 |
| $300M to 1B | 1.03 | 1.37 | 1.28 | -0.40 |
| over $1B | 0.50 | 0.79 | 0.95 | 0.00 |
| unknown (40% of rows) | 1.53 | 1.96 | 0.34 | -0.98 |

## The volatility baseline is a warning

Buying the 10 most volatile eligible stocks each Wednesday (4,680 picks, before costs, survivors only):

| | Touch 2x | Touch -50% | Mean 21-day return | Median |
|---|---|---|---|---|
| All eligible | 1.94% | 2.35% | +0.65% | -1.5% |
| 10 most volatile | 6.97% | 9.64% | -2.46% | -8.5% |

One line of arithmetic gets 3.6x lift and still loses money. So "top-10 precision at least 2x the base rate" is too easy to pass.

## How large could the survivorship bias be?

Unknown until dead companies are included. If they are 35 to 50% of eligible stock-days and double 0.5 to 3 times as often as survivors, the true touch rate is about 1.2 to 3.1%. Returns are the bigger problem: missing bankruptcies make every average return above too optimistic.

## Limits of these numbers

- Survivors only. More recent years also contain more stocks because of newer listings.
- Market cap comes from matching SEC and Yahoo company names; 40% of rows are unmatched. Share counts are assumed public 30 days after their cover date.
- 4.5% of doublings include an overnight jump of 2.5x or more. Some may be unrecorded reverse splits.
- Some SPACs pass the name filter.

## Reproduce

    pip install -r requirements.txt
    python -m pytest -q
    python -m stockmodel.pilot_download   # resumable, random order
    python -m stockmodel.base_rate        # market cap also needs SEC frames in data/sec/
