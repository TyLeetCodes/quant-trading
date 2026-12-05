# Network lab notes

One entry per run of the scheduled network lab task (newest last). The rules are in mlp_odds.py's docstring, the
experiments in lab/queue.md, every score in reports/mlp_lab_log.csv. Plain words; numbers come from the files.

## 2026-11-23 (by hand, before the first scheduled run)

- Session 1 ended with three experiments, all reverted, and the starting network failing its one test on the
  years from 2022 on (growth odds 0.07 against the live book).
- Astra 6.2 and Grok reviewed the plan for a scheduled task (research_notes/mlp loop/round 2.md). Both said a
  loop that keeps testing on the same six years would mostly find noise, and that the old keep test was too weak.
  The test was replaced the same day, before any further experiment: a change must now beat the live book on the
  development years by the same bar it will face later, and rank the stocks better than the trend score does.
- The starting network under the new test: growth odds 0.22 against the live book (needs 0.90), rank IC +0.014
  against the trend score's +0.006 over 71 months. It is the reference, not an experiment.
- Four experiments are written in lab/queue.md. The code refuses a fifth. After them the lab is closed to
  history.
- A forward record started: after each close the network's forecast for every stock is logged, and scored 21
  sessions later (signals/mlp_forecasts.csv, signals/mlp_forward.csv). That is where new evidence will come from.
  Both reviewers put the honest wait at years.

## 2026-11-23, later (by hand): the pattern-finder

- The owner asked for a model that finds its own trends and correlations instead of the textbook ones. Built as
  discover_odds.py: it makes 945 candidate patterns out of each stock's open, high, low, close and volume and 15
  outside series (bonds, gold, oil, the dollar, sectors, the VIX), and every month keeps the 10 that held up in
  both halves of everything it had seen so far. Its rules were written and committed before it was scored.
- Result on the development years, one run: it did not pass. Its book grew faster than the live book in 33% of
  simulated histories (it needs 90%), 27.4% a year against 28.5%. Its ranking of the stocks was no better than a
  coin: rank IC -0.011 against the trend score's +0.006, and what it added to the trend score was below zero
  (partial rank IC -0.028). When it disagreed with the trend score about two stocks it was right 49% of the time.
- What it found looked convincing from the inside. It kept three quarters of its patterns from month to month,
  and each had worked in both halves of its own past. Its favourite, used in 55 of 73 months: distance from the
  one-year average combined with how closely the stock moves with chip stocks. None of it carried to months the
  machine had not seen. That is what a search over many patterns on ten stocks looks like: the finds are real in
  the past and absent in the future.
- It is not in the live book. It now logs its forecast and the ten patterns behind it after every close
  (signals/discover_forecasts.csv, signals/discover_found.csv), scored 21 sessions later
  (signals/discover_forward.csv). That record is the only place it can still earn anything.
- The lab's budget went from 4 to 5 for this run. The four experiments in lab/queue.md are untouched and still
  wait for the scheduled task.

## 2026-11-23, evening (by hand): why the pattern-finder failed, and the daily calls

- Why it failed, checked on its own run. The ten patterns it trusted each month had worked in their own past
  (rank IC +0.108) and did nothing in the month that followed (+0.003). When every stock was handed another
  stock's future, it "found" patterns that looked just as good (30% of those shuffles looked better than the real
  thing). With ten stocks, luck's best ten out of 945 tries always look convincing. Grok's review agrees and adds
  that the multiplied pairs made the contest easier to win (research_notes/mlp loop/round 3.md).
- The fix is not another test on old years; those are used up. It is a rebuilt machine that is judged only on
  days that have not happened: daily_calls.py. About 500 stocks instead of ten, no multiplied pairs, and a noise
  bar: a pattern gets a vote only by how far its record beats what the best of 345 patterns reaches by luck.
- Every day after the close it ranks the stocks for the next 21 sessions (the official board), the next 5 and
  the next 1, and logs which third it favours and which it avoids, for the market and for the bot's own names.
  When a call comes due it is marked right or wrong. A plain 12-month trend ranking is scored beside it.
  The page to read is reports/daily_calls.md.
- First dry run, before any real call: at 21 and 5 sessions the strict entry had no view, because nothing stood
  out from luck. At 1 session it trusted 13 patterns, and all 13 are versions of the 12-month trend the bot
  already uses. A second entry, "best guess", was added so there is a call to watch every day; it uses patterns
  that stand out one at a time (7 at 21 sessions, about what luck alone gives; 24 at 5; 75 at 1).
- No verdict before 20 non-overlapping official calls, about 20 months. Until then the page says "too early".

## 2026-11-23, night (by hand): the past test, probabilities, and counting the crowd

- The owner asked why wait 20 months when all of the past is there. Fair: the machine's record on the past is now
  the first verdict. Every fifth session since 2019 each call was rebuilt with only what was known that day and
  checked against what followed. New days now only confirm or contradict it.
- Result: no entry passes. For the next 21 sessions the best guess was right 31 times in 73 (a coin gets 28 to
  45). For the next 5 it was right 180 times in 366. The nearest miss is the strict entry's next-session calls:
  right 76 times in 124 (61%, more than a coin's 51 to 73), but its wins were small and its losses large enough
  that the average gain is not clearly above zero. It is marked "fails", with that reason.
- Every call now carries a probability, and each of the bot's stocks a chance of beating the typical stock.
  They come from that same past record, pulled toward 50%, and every real result from now on moves them. They
  are all near 50% (47% to 53% for the stocks), because that is what the record supports. The probabilities are
  checked as well: when it says 53%, did it happen about 53% of the time?
- The owner's point that many lucky-looking things at once may be one real thing nobody proved is now counted
  every day. On 2026-11-23, for the next session, 75 patterns stood out one at a time where luck rarely gives more
  than 43: something real is there, and it is mostly the 12-month trend seen through many windows. For the next
  5 and 21 sessions the counts (24 and 10) are inside what luck gives.

## 2026-11-23, late (by hand): the research round, and the clock

- The owner asked for research on how to make the machine smarter: five Opus researchers, Astra and Grok, and our
  own numbers. The decision is in reports/Making the machine smarter (2026-11-23).md.
- The most important finding is about the clock. The machine makes its calls after the close but was scoring
  them from that close, a price nobody can trade at once it is known. The trend's whole next-session edge sat in
  the step from the close to the next open. Measured from the next open (rules v3), nothing stands out at any
  horizon. The trading bot acts at 15:30, before the close, so this does not take away the bot's trend.
- Why the machine was nearly blind: its 332 patterns are about 9 ideas, and 500 stocks behave like about 28,
  because every ranking rides the market and the sectors. Real edges in large companies are smaller than the
  smallest it could see. Stripping out the shared moves is the largest gain available and needs no new data.
- News and Trump: shocks reliably predict how large the next moves will be, for weeks, and which stocks react
  most. They do not predict direction, in our data or in the published studies.
- New days are now judged by a running evidence score that can be read every day (1 is nothing, 20 confirms).

## 2026-11-23, last entry of the day (by hand): closing out on news, and the machine rebuilt (v4)

- "See the news and close out." Tested on the bot's own book with six rules written first
  (reports/news_stop_odds.md). Closing out completely after a shock barely helps: on the market's 37 worst
  shock days half of the fall had already happened by the open, and over the next 5 sessions the market was up
  67% of the time. What does lose less is holding half the book for a month after any market shock: the worst
  fall was 25% instead of 36% (and 31% instead of 41% on the bot's current names), the worst single day was
  halved, and it cost 0.8% a year of growth. That is the owner's choice; it is not wired into the bot.
- News direction is now closed on daily data. A stock's own shock, a market shock, and (Grok's idea) the
  shocked stock's sector peers: none predicts direction. The size of later moves is strongly predictable.
- The machine was rebuilt as version 4: every company that was in the index on the day, including the dead
  ones; market and sector moves removed; one learner that only speaks when the whole crowd of patterns beats
  luck; the trend standing aside when it has been wild; and separate entries for new information.
- Its record on the past: nothing passes. The nearest is the trend on calm days (right 18 of 30 times over 21
  sessions, with milder worst cases). "Busy month keeps going" went the wrong way. Profitability showed
  nothing. The learner had no view at 21 or 5 sessions on any old day.
- Removing the shared moves made the instrument sharper, though less than hoped: the list is now worth about 74
  independent stocks, up from about 28.
- Still to come: the two earnings entries, when the earnings file has finished downloading.

## 2026-11-23, after the day's summary (by hand): the bad-news gap test

- The owner's point: news like a chief executive being reinstated obviously sends the stock up. It did: Nvidia
  opened 33% higher on 2026-11-23. But the whole move was in the opening price; from that open to the close it
  lost 1.2%.
- The opposite hint (stocks that open more than 10% down keep falling) was tested as the project's first event
  test: only the stocks it happened to, from the open, on the list that includes dead companies. No pattern:
  1,209 cases, and exactly half fell further over the next five sessions while half bounced. The average loss of
  about 1% comes from a few disasters.
- A reading, not a verdict: stocks that opened more than 10% UP then lagged the average stock (t -3.3), mostly
  in the earlier years. Buying obvious good news at the open has, if anything, lost money.
- Started the same evening: two more data sets that are not prices, both ranked highest by the research:
  company announcements filed with the SEC (8-K filings, with the second they became public) and short interest
  with its true publication dates. The earnings calendar is still downloading.

## 2026-11-23, night (by hand): two tests on information that is not prices

- Company announcements. Every material announcement is filed with the SEC and stamped to the second, so there
  is now a timed record of real news for all 503 companies (73,410 filings). The test: when a stock makes a big
  move, does it matter whether an announcement was behind it? The textbook says moves with news continue and
  moves without news turn back. Here, neither: 9,196 big moves, and the two groups behaved the same afterwards.
- Short interest (how many shares are sold short), used only from the day each figure was published. The least
  shorted third of stocks beat the most shorted third by about 1% a year, which is well inside luck.
- Together with profitability (nothing) and busy/quiet month (the wrong way round), that is four ideas beyond
  price patterns tested on large companies, and none adds anything. The earnings tests are the last on the list.

## 2026-11-23, end (by hand): the earnings entries, other lenses, and versions

- The earnings file finished (20,995 announcements). Both earnings entries were tested and neither passes:
  stocks that beat the forecast did no better afterwards (right 36 of 73), and stocks about to report did
  slightly better over the following week (right 192 of 353), inside what a coin does.
- That completes the list for large companies. Price patterns, events, and information that is not price have
  each had one test with its rule written first. What stands: the slow trend, best on calm days, and the size of
  moves, which is strongly predictable.
- Grok was asked whether the project was looking through the wrong lens. Partly: a ranking of which stock does
  better cannot see how much stocks move, and that is where the predictability is (a link of 0.65 against 0.013
  for the trend). Holding less of the names that fall hardest was tested: it helps a little, less than simply
  halving everything after a shock.
- Versions: VERSIONS.md now lists every version of the bot and of the machine and how a change is made. Two
  candidate versions of the bot run in shadow from 2026-11-24 (reports/shadow_versions.md).

## 2026-11-23, last (by hand): calculated risk

- The owner's instruction: do whatever makes the most money, and sometimes take a calculated risk. By that aim,
  holding half after a shock is not taken: over forty years of the Nasdaq-100 it ended with less money in nine
  simulated histories out of ten.
- The calculated risk that the data supports is small, steady borrowing. Holding 1.25 times the book ended with
  more money in 84% of simulated histories since 1986 and 99% on the stock list chosen without hindsight, about
  1.2% and 4% a year more. It became candidate version B3.0 and runs in shadow from 2026-11-24.
- What it costs: every fall is a quarter deeper. In a crash like 2000-2002 the book would have fallen 90%
  instead of 83%. And its advantage on the index came from the last twenty years; in the first twenty it was a
  coin flip.
- More than that is not calculated: 1.5 times grew faster still but fell 95% in 2000-2002, and 3 times ended
  below not borrowing at all. Borrowing in calm times and cutting after shocks did worse than steady borrowing.
- Nothing was switched on. B3.0 is on the agenda of the 2026-12-12 review, after the monthly self-review has
  re-tested it; the order code would need a tested change for borrowing first.

## 2026-11-23, very last (by hand): meme stocks, crypto stocks and candles

- The owner asked whether there are patterns in meme and crypto stocks and in candles there. Unlike the large
  companies, yes. Four tests with rules written first (reports/meme_crypto_results.md):
- Nights against days: both groups made their gains between the close and the next open and lost during the
  day. Meme stocks +0.16% a night and -0.11% a day; crypto stocks +0.50% a night and -0.10% a day. For meme
  stocks it has faded and trading costs eat what is left. For crypto stocks a large part is simply Bitcoin
  rising while most of the clock is outside market hours.
- Spikes fade: a meme stock that jumps more than 15% on heavy volume lagged the others over the next five
  sessions two times in three.
- Bitcoin's overnight move is already in the crypto stocks' opening price; nothing is left after the open.
- Candles: one pattern of 39 survived, and backwards: the "hammer" after a five-day fall, read in the textbooks
  as a turn upwards, was followed by a further fall.
- These lists were chosen knowing which names became famous, so the finds are leads. Two overnight-only books
  now run in shadow (reports/shadow_versions.md); the fade and the hammer are reasons not to buy, which a book
  that only buys can use only by staying out.

## 2026-11-28 (scheduled run): the last four experiments, nothing passed, and the lab is closed

- What happened: the four experiments in lab/queue.md were run in order, one try each. All four were reverted
  by the code. Nothing passed. The starting network ("v1 baseline") stays as it was, and its forward record goes
  on unchanged. With the pattern-finder's run on 2026-11-23 this spends all five tries: the lab is now closed to
  the old years, and from here new evidence comes only from the forward record.
- Experiment 1, "v3 ridge on the four slow inputs": the network was replaced by a plain straight-line fit with
  heavy shrinkage on four slow trend measures (6- and 12-month move, distance from the 200-day average, distance
  from the one-year high). Growth odds against the live book 0.03 (needs 0.90). Rank IC -0.109 against the trend
  score's +0.006: it ranked the stocks the wrong way round more often than not. Partial rank IC -0.057.
  Verdict: revert (growth odds 0.03, below 0.5 in both halves, 0.00 without 2019; ranking no better than the
  trend score's, also without one stock or one year).
- Experiment 2, "v3 ridge on all 14 inputs": the network was replaced by a straight-line fit with light
  shrinkage on the same 14 inputs, fitted on the same rows the network trains on. Growth odds 0.29. Rank IC
  -0.045 against the trend score's +0.006. Partial rank IC +0.023. Verdict: revert (growth odds 0.29, halves
  0.14 and 0.53, 0.10 without 2019; ranking no better than the trend score's).
- Experiment 3, "v3 two hidden units": the same network with 2 hidden units instead of 16 (33 weights instead of
  257). Growth odds 0.09. Rank IC -0.119 against the trend score's +0.006. Partial rank IC -0.082.
  Verdict: revert (growth odds 0.09, halves 0.16 and 0.14, 0.01 without 2019; ranking no better than the trend
  score's).
- Experiment 4, "v3 blend 80% trend rank, 20% network rank": it ran because the starting network's partial rank IC
  (+0.091) was above 0. The network was unchanged; the score handed to the tilt was 80% the trend ranking and 20%
  the network's. Growth odds 0.02. Rank IC +0.016 against the trend score's +0.006, and that small ranking gain
  held without any one stock or year. Partial rank IC +0.042. Verdict: revert, because its book grew more slowly
  than the live book (26.9% a year against 28.5%; growth odds 0.02, halves 0.01 and 0.21, 0.00 without 2019).
  A ranking gain of +0.01 is a fraction of a standard error over 71 months; it is not progress. I did not look
  into why a score so close to the trend score grew more slowly: that would be designing from a verdict, and the
  budget is spent anyway.
- How the code was checked before each scored run: the gradient check and the lookahead check passed every time;
  for the two straight-line fits, a scratch test outside the repository recovered planted coefficients, and the
  forecast for a day was the same when every price after that day was removed. One false alarm in my own
  test (it asked for a forecast at a date before the first one exists) was fixed in the test, not in the code.
- Forward record: healthy. Rows for both lists on every US trading day since 2026-11-23 (11-23, 11-24, 11-25,
  11-27; 11-26 was Thanksgiving), 10 stocks on the end-2014 list and 12 on the shipped list, all "v1 baseline".
  Nothing is scored yet: the first forecast (2026-11-20) is 21 sessions old around 2026-12-21, so the first
  monthly report comes in January. No verdict is possible before 252 sessions after the variant's own date, and
  both reviewers expect years.
- Nothing broken; no fix made.

## 2026-12-05 (scheduled run): two days missing from the forward record

- What happened: no experiment was run, because all five tries are spent and the lab is closed. The forward record
  is missing two trading days: Tuesday 2026-12-01 and Wednesday 2026-12-02 have no forecast rows on either list.
  Every other US trading day since 2026-11-23 is there (11-23, 11-24, 11-25, 11-27, 11-30, 12-03, 12-04; 11-26 was
  Thanksgiving), 10 stocks on the end-2014 list and 12 on the shipped list, all "v1 baseline". The two days stay
  missing: the rules forbid filling them in afterwards.
- What I could establish: the whole mlp-log job left nothing for those two evenings. The pattern-finder's record
  and the daily calls, saved by the same job, skip the same two days. Other jobs (monitor state, daily state, the
  daily review) saved normally on 12-01 and 12-02, so the repository was accepting pushes. Nothing in the job's
  files (the workflow, mlp_odds.py, discover_odds.py, requirements.txt) changed in that window.
- The likely cause is GitHub running this job very late. The job is scheduled for 22:10 and 23:40 UTC, but its
  saves landed at 10:54 and 12:13 UTC on 12-01 (the 11-30 runs, about 13 hours late), then not again until 21:38
  and 22:21 UTC on 12-03 (most likely the 12-02 runs, about a day late; they logged 12-03, the newest close by
  then). The 12-04 rows were saved at 03:44 UTC on 12-05. The code logs only the newest close when it runs, so a
  run that arrives after the next day's close skips a day, and a run that fails skips it too.
- What I could not establish: whether the 12-01 runs failed (for example a Yahoo download error) or never started,
  and whether GitHub dropped queued runs. That needs the run list in the repository's Actions tab, which I cannot
  see: the GitHub API from this sandbox refused, with a message that the repository may have been renamed.
- I made no fix: I found no defect in log_forward or the workflow that a small test could show, and logging missed
  days later would break the rule that a forecast is what the code said on that day.
- The first forecast (2026-11-20) becomes 21 sessions old around 2026-12-21, so nothing is scored yet and there is
  no monthly report this month. No verdict is possible before 252 sessions after the variant's own date, and both
  reviewers expect it to take years.
