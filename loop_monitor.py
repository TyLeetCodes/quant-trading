"""Run the monitor every few minutes for the rest of the trading day, inside ONE GitHub Actions job, and hand the day
on to a fresh run before this job's time runs out.

Why: GitHub's cron is best-effort. On 2026-11-19 it fired no run between 09:30 and 16:00 ET. On 2026-12-07 it fired
nothing after 08:57 UTC, and the backup Windows task on the user's PC could not help because the PC was shut down all
day. That session was missed. Now any run that fires on a trading day before the close keeps the day alive by itself:
it waits for the open if needed, runs passes until near the 6 h job limit, then starts its own successor with
`gh workflow run` (GITHUB_TOKEN may trigger workflow_dispatch) and exits. The successor queues behind this job's
concurrency group and carries on. Cron and Windows triggers stay as extra starts. State is committed after every pass.
"""
import datetime as dt
import os
import subprocess
import sys
import time

import monitor

START = time.time()
DEADLINE = START + 5 * 3600 + 40 * 60  # stay under the 6 h job limit with time to save state
# Pre-open passes (prediction-market snapshots) every 5 min only when the open is this near; further out, idle and
# snapshot hourly. Waiting no longer burns the day: a run that reaches DEADLINE before the close hands off (see above).
PREOPEN_WAIT_MIN = 75
MIN_RUN_FOR_HANDOFF = 10 * 60  # a run that crashes sooner does not hand off, so a broken run cannot chain forever


def wait_for_open(clock, now):
    """Pre-open: True when the open is within PREOPEN_WAIT_MIN minutes (dense passes)."""
    return (dt.datetime.fromisoformat(clock["next_open"]) - now).total_seconds() / 60 <= PREOPEN_WAIT_MIN


def day_done(clock, now):
    """True when the market is closed and does not open again today (after the close, weekends, holidays)."""
    return not clock["is_open"] and dt.datetime.fromisoformat(clock["next_open"]).date() != now.date()


def pause_seconds(clock, now):
    """How long to sleep before the next pass."""
    if clock["is_open"]:
        to_close = (dt.datetime.fromisoformat(clock["next_close"]) - now).total_seconds() / 60
        return 120 if to_close <= 45 else 300  # denser near the close so the rebalance window gets retries
    if wait_for_open(clock, now):
        return 300
    to_dense = (dt.datetime.fromisoformat(clock["next_open"]) - now).total_seconds() - PREOPEN_WAIT_MIN * 60
    return max(60, min(3600, to_dense))  # idle until the dense window, hourly snapshots meanwhile


def sh(*cmd):
    return subprocess.run(list(cmd), check=False).returncode


def save_state():
    sh("git", "add", "state.json", "signals/")
    sh("git", "add", "options_state.json")  # separate add: a missing file must not abort the one above
    if sh("git", "diff", "--cached", "--quiet") != 0:
        sh("git", "commit", "-q", "-m", "monitor state")
        sh("git", "pull", "-q", "--rebase", "-X", "theirs")  # rebase keeps THIS run's state (the newest) on conflict
        sh("git", "push", "-q")


def one_pass():
    sh(sys.executable, "monitor.py")
    sh(sys.executable, "options_earnings.py")  # separate experiment; its failures never stop the loop
    save_state()


def hand_off():
    """Start the next monitor run; it queues behind this one (concurrency group) and continues the day."""
    if not os.environ.get("GITHUB_ACTIONS"):
        print("not on GitHub Actions: no hand-off")
        return
    rc = sh("gh", "workflow", "run", "monitor.yml", "--ref", os.environ.get("GITHUB_REF_NAME", "master"))
    print("handed off to a new monitor run" if rc == 0 else f"HAND-OFF FAILED (rc={rc}): the day relies on cron now")


def main():
    if os.environ.get("FORCE") == "1":  # manual forced run: one pass, old behaviour
        one_pass()
        return
    while True:
        now = dt.datetime.now(monitor.NY)
        clock = monitor.alpaca("GET", "/clock")
        if day_done(clock, now):
            print("market closed for the day")
            one_pass()  # lets after-close bookkeeping (alerts, state) run once
            return
        if clock["is_open"]:
            one_pass()
        else:
            sh(sys.executable, "monitor.py")  # before the open monitor only snapshots prediction markets + posts
            save_state()
        left = DEADLINE - time.time()
        if left <= 0:
            hand_off()
            return
        time.sleep(min(pause_seconds(clock, now), left))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        # a crash mid-day (e.g. an Alpaca outage) must not end the day's chain, unless the run crashed right away
        if time.time() - START >= MIN_RUN_FOR_HANDOFF:
            hand_off()
        raise
