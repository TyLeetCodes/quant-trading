# Candidate versions of the bot, in shadow

Updated after the close on 2026-12-04. Counting from 2026-11-24. Computed from the rules and daily prices, not from the account's fills. Nothing here trades.

**In shock mode today: yes.** The latest market shock was 2026-11-23 (+7.0%); the candidates hold less for 13 more sessions. The names that fall hardest when the market falls, as measured today: AVGO, TSM, AMD, ORCL.

| Version | Sessions | Return since the start | Against the live book | Worst fall | Worst session | Share invested today |
|---|---|---|---|---|---|---|
| B2.1 live book (trend tilt, fully invested) | 8 | -1.40% | +0.00% | -3.75% | -3.01% | 95% |
| B2.2 half after a shock | 8 | -0.60% | +0.80% | -1.85% | -1.49% | 47% |
| B2.3 trim amplifiers after a shock | 8 | -0.99% | +0.41% | -3.08% | -2.19% | 86% |
| B3.0 steady 1.25x (borrowing a quarter) | 8 | -1.82% | -0.42% | -4.69% | -3.78% | 119% |
| C1.0 the live book with 5% in Bitcoin (held) | 8 | -2.02% | -0.63% | -4.12% | -2.86% | 95% stocks, 5% Bitcoin |

A few weeks of this say almost nothing: the candidates differ from the live book only after shocks. Their record on the past is in VERSIONS.md.

## Sleeves in shadow: holding only overnight

Separate small books, not part of the bot. On the past, meme and crypto stocks made their gains between the close and the next open and lost during the day (reports/meme_crypto_results.md). The lists were chosen with hindsight, so only these new days count.

| Sleeve | Sessions | Return since the start | Worst session |
|---|---|---|---|
| S1.0 crypto stocks, nights only (after 10 bp a night) | 8 | -12.32% | -6.04% |
| S2.0 meme stocks, nights only (after 10 bp a night) | 8 | -3.92% | -2.81% |
| for comparison: crypto stocks held day and night | 8 | -3.92% | -8.79% |
| for comparison: meme stocks held day and night | 8 | +10.76% | -0.74% |

## How a candidate becomes the bot's rule

1. Growth: the monthly self-review (learn.py) re-tests it against the live book; three passes in a row flag it for switching on.
2. Risk: the owner may choose a candidate that loses less but grows slower. That is a preference, not something a test can decide.
Either way the change gets a version number and a line in VERSIONS.md, and the old version stays one switch away.
