# 2stackMLB Offseason Shadow Note — 2026-12-25

Champion remains KS1-LGB+dual-Poisson. 2stackMLB is shadow-only. No promotion. No official model training.

## Status
- BBS isolate-skip already on main (isolate_unmatched=True).
- Latest scheduled runs succeeding. No CRON_GAP.
- Slate: 0 official games (offseason / Christmas). predictions.parquet empty.
- Official Brier: 0.2375 on n=250 historical locked rows. new_grades=0.
- NYY/NYM and CWS remain sits when slate returns.

## Safe next research (shadow only)
- Walk-forward on existing graded_ledger.json + locked prediction rows.
- Failure taxonomy on historical misses (one miss is not a retrain).
- Shadow attach of Elo/Markov/market-prior/GLM without touching KS1 p_home.

Do not rewrite KS1 p_home, locks, or ledgers. Do not dispatch ingestion. Do not activate watchdog.
