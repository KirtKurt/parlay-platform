# 2stackMLB Shadow Research Status 2026-12-08

Champion remains KS1-LGB+dual-Poisson. 2stackMLB is shadow-only. promoted=false.

BBS identity isolate-skip is committed on main (isolate_unmatched=True; missing_bbs_identity exclusions).

## Next safe research (no official training)
- Chronological walk-forward on graded_ledger + locked rows already available in PR 711 harness.
- Failure taxonomy: one miss is not a retrain.
- Shadow attach of KS1 p_home/lambda/close into decide().

Do not promote. Do not rewrite KS1 p_home, locks, or ledgers. Do not dispatch ingestion workflow.

System health at cycle start: hourly schedule on time (latest run 48080342287 success, ~6.5m), slate empty (offseason), official Brier 0.2375 on n=250 locked rows, new_grades=0.
