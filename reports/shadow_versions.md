# Candidate versions of the bot, in shadow

Updated after the close on 2026-12-11. Counting from 2026-11-24. Computed from the rules and daily prices, not from the account's fills. Nothing here trades.

**In shock mode today: yes.** The latest market shock was 2026-11-23 (+7.0%); the candidates hold less for 8 more sessions. The names that fall hardest when the market falls, as measured today: AVGO, TSM, AMD, ORCL.

| Version | Sessions | Return since the start | Against the live book | Worst fall | Worst session | Share invested today |
|---|---|---|---|---|---|---|
| B2.1 live book (trend tilt, fully invested) | 13 | -3.62% | +0.00% | -7.19% | -3.01% | 94% |
| B2.2 half after a shock | 13 | -1.67% | +1.94% | -3.59% | -1.49% | 47% |
| B2.3 trim amplifiers after a shock | 13 | -2.92% | +0.70% | -6.02% | -2.21% | 85% |
| B3.0 steady 1.25x (borrowing a quarter) | 13 | -4.62% | -1.00% | -8.96% | -3.78% | 118% |
| C1.0 the live book with 5% in Bitcoin (held) | 13 | -4.63% | -1.01% | -7.88% | -3.56% | 95% stocks, 5% Bitcoin |

A few weeks of this say almost nothing: the candidates differ from the live book only after shocks. Their record on the past is in VERSIONS.md.

## Sleeves in shadow: holding only overnight

Separate small books, not part of the bot. On the past, meme and crypto stocks made their gains between the close and the next open and lost during the day (reports/meme_crypto_results.md). The lists were chosen with hindsight, so only these new days count.

| Sleeve | Sessions | Return since the start | Worst session |
|---|---|---|---|
| S1.0 crypto stocks, nights only (after 10 bp a night) | 13 | -13.85% | -6.04% |
| S2.0 meme stocks, nights only (after 10 bp a night) | 13 | -4.80% | -2.81% |
| for comparison: crypto stocks held day and night | 13 | -15.04% | -8.79% |
| for comparison: meme stocks held day and night | 13 | +8.27% | -2.81% |

## How a candidate becomes the bot's rule

1. Growth: the monthly self-review (learn.py) re-tests it against the live book; three passes in a row flag it for switching on.
2. Risk: the owner may choose a candidate that loses less but grows slower. That is a preference, not something a test can decide.
Either way the change gets a version number and a line in VERSIONS.md, and the old version stays one switch away.
