# 2stackMLB Shadow Walk-Forward

Champion remains KS1-LGB+dual-Poisson. This is shadow-only.

## Status
- BBS isolate-skip already on main (isolate_unmatched=True; unmatched/ambiguous BBS continue; missing_bbs_identity -> exclusions; no slate fail).
- Official graded n=250, Brier=0.2375, new_grades=0 as of 2026-12-07 nightly.
- No predictions for 2026-12-07 (offseason/no games).

## Next safe research
- Chronological walk-forward on graded_ledger + locked rows.
- Failure taxonomy (one miss != retrain).
- Shadow attach of Elo/Markov/market-prior/GLM.

Never train or promote an official model. No SCHEMA/publish path changes. No KS1 p_home rewrite.

## Bottleneck
Offseason data availability for live slate; research on historical graded locks only.
