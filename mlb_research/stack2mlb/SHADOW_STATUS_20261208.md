# 2stackMLB Shadow Status 2026-12-08

Champion remains KS1-LGB+dual-Poisson. This stack is shadow-only.

## Current evidence
- Official graded locks from latest nightly: n=250, Brier=0.2375, new_grades=0.
- Slate: 0 games (off-season).
- BBS isolate-skip already on main; no current identity failures.

## Safe next research (do not train official model)
- Chronological walk-forward on graded_ledger using existing shadow components (Elo, Markov, market-prior, GLM).
- Failure taxonomy on the 250 rows: classify misses by starter status, lineup confirmation, market disagreement.
- Shadow attach of KS1 p_home into decide() for comparison only.

No SCHEMA changes. No p_home rewrite. No merge.
