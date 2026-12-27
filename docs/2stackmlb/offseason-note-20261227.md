# 2stackMLB Shadow Research Note — 2026-12-27

Champion remains KS1-LGB+dual-Poisson. 2stackMLB is shadow-only. Do not promote. Do not train an official model.

## Status
- Latest scheduled ingestion on main: run 52080720608 (2026-12-27T08:21Z) succeeded. Artifacts present. In-progress run 52087176058 at 09:19Z.
- Official graded ledger: Brier 0.2375 on n=250 locked rows; new_grades=0.
- Today's slate: 0 prediction rows (offseason). No confirmed/projected games. NYY/NYM and CWS sits irrelevant.
- BBS identity isolate-skip is present on main (isolate_unmatched=True in daily.py). Unmatched events do not kill the slate.

## Next safe research (shadow only)
- Chronological walk-forward on graded_ledger + locked rows when available.
- Failure taxonomy: one miss is not a retrain.
- Shadow attach of Elo/Markov/market-prior/GLM without touching KS1 p_home.

No SCHEMA/publish path changes. No locks or ledgers rewritten. PR 712 watchdog not activated.
