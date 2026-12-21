# 2stackMLB Shadow Offseason Note 2026-12-21

Champion remains KS1-LGB+dual-Poisson. 2stackMLB is shadow-only. Do not promote.

## Status
- BBS isolate-skip is committed on main (`isolate_unmatched=True` in `ks1/daily.py`). Unmatched BBS continue; missing BBS become exclusions. Duplicate-BBS and schema hard-fail.
- Latest scheduled ingest 50702614795 (2026-12-21T00:42:22Z) succeeded. Artifacts: ks1-daily, ks1-nightly present.
- Offseason: official_games=0, prediction rows=0 for 2026-12-20. No slate.
- Official Brier=0.2375 on n=250 locked rows; new_grades=0.

## Safe next research (shadow only)
- Walk-forward on existing graded_ledger.
- Failure taxonomy update from prior locks.
- Shadow attach of Elo/Markov without changing p_home.

No training of official model. No SCHEMA/publish path change. No merge.
