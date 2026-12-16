# 2stackMLB Failure Taxonomy (Shadow-Only)

Date: 2026-12-16
Champion remains KS1-LGB+dual-Poisson. 2stackMLB is shadow-only; promoted=false.

## Purpose
Classify historical graded locks by failure mode without altering p_home, locks, or ledgers.

## Categories
- Market disagreement >8pp
- Starter uncertainty (probable vs confirmed)
- Low coverage (missing BBS/lineup)
- High edge but loss (overconfidence)
- Close game vs blowout

## Hourly update 2026-12-16 12:22 UTC
Official KS1 graded: Brier=0.2375, n=250, new_grades=0 (from run 49784464830 nightly).
Today slate: 0 rows (offseason). BBS isolate-skip already on main (isolate_unmatched=True).
No SCHEMA/publish changes.

## Next safe research
Chronological walk-forward harness against existing graded_ledger.json only.
No training, no official model, no p_home rewrite, no lock/ledger mutation.
Shadow attach deferred until walk-forward evidence exists.
