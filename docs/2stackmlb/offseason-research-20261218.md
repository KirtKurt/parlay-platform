# 2stackMLB Offseason Research Note — 2026-12-18

Champion remains KS1-LGB+dual-Poisson. 2stackMLB is shadow-only. Do not promote. Do not train an official model.

## Status
- BBS isolate-skip is committed on main (via #953).
- Latest scheduled ingest 50314153711 (2026-12-18T14:20Z) succeeded in ~8m.
- Official Brier 0.2375 on n=250 locked rows; new_grades=0.
- Today's slate: 0 official games (offseason).

## Safe next research (shadow only)
1. Chronological walk-forward on graded_ledger.json + locked prediction rows from existing artifacts. Report agreement with KS1 and market. No model fit.
2. Failure taxonomy on existing graded misses. One miss is not a retrain signal.
3. Shadow attach of Elo/Markov/market-prior/GLM scores to retained locks. Persist under mlb/ks1/stack2mlb-shadow-v1/ only.

No SCHEMA, p_home, lock, or ledger changes. No workflow dispatch.
