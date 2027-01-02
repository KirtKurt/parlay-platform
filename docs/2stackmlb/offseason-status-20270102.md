# 2stackMLB Offseason Shadow Status — 2027-01-02

Champion remains **KS1-LGB+dual-Poisson**. 2stackMLB is shadow-only. No promotion. No official model training. No p_home/lock/ledger changes.

## Current official state (from latest successful main run 53259922804)
- Official Brier: 0.2375 on n=250 graded locks
- new_grades: 0
- Today's slate (2027-01-02): 0 prediction rows (offseason)
- BBS isolate-skip already on main (isolate_unmatched=True)

## Safe next research options (shadow only)
- Chronological walk-forward on existing graded_ledger
- Failure taxonomy update from loss_trace
- Shadow attach of Elo/Markov/market-prior against frozen KS1 locks

Do not train, do not merge to main, do not dispatch ingestion.
