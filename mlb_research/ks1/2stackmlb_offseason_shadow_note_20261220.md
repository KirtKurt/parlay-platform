# 2stackMLB Shadow Offseason Note - 2026-12-20

Champion remains KS1-LGB+dual-Poisson. 2stackMLB is shadow-only; promoted=false.

## Status
- BBS identity isolate-skip is committed on main.
- Official Brier on 250 locked rows: 0.2375 (new_grades=0).
- No official games on 2026-12-20 slate (predictions.parquet empty).
- NYY/NYM and CWS fights remain sits.

## Next safe research
- Walk-forward on existing graded_ledger without training official models.
- Failure taxonomy expansion for shadow only.
- Do not dispatch ingestion, rewrite locks/ledgers/p_home, or promote.

No SCHEMA changes. No publish path changes.
