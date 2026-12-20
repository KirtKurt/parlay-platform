# 2stackMLB Shadow Offseason Note — 2026-12-20

Champion remains KS1-LGB+dual-Poisson. 2stackMLB is shadow-only. Do not promote. Do not train an official model. No p_home, lock, or ledger rewrite.

## Status
- BBS isolate-skip is committed on main (`isolate_unmatched=True` in `ks1/daily.py`). Unmatched BBS continue; missing BBS become exclusions. Duplicate-BBS-to-one-game and schema/truncation remain hard errors.
- Latest scheduled ingest (run 50606788755, 2026-12-20T09:19Z) succeeded in ~7m. Artifacts: ks1-daily, ks1-nightly present.
- Today slate: 0 rows (MLB offseason). Confirmed/projected: 0. NYY/NYM and CWS sits irrelevant.
- Official historical Brier: 0.2375 on n=250 graded locks. new_grades=0. ACCURACY for new locked rows: UNAVAILABLE.

## Safe next research (shadow only)
- Walk-forward on existing graded_ledger.
- Failure taxonomy update from historical misses.
- Shadow attach of Elo/Markov/market-prior against frozen KS1 outputs.

No SCHEMA/publish path changes. No workflow dispatch. No merge.
