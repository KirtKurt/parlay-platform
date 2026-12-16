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

## Next
Walk-forward on existing graded rows only. No new model training for official path.
No SCHEMA or publish path changes.

## Hourly update 2026-12-16 10:16 UTC
Official KS1 graded: Brier=0.2375, n=250, new_grades=0 (from run 49762815591 nightly).
Today slate: 0 rows (offseason). BBS isolate-skip already on main.
Next: implement chronological walk-forward harness against graded_ledger without training or attaching to official path.
