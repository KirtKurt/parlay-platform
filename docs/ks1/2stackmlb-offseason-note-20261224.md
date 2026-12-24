# 2stackMLB offseason research note — 2026-12-24

Champion remains KS1-LGB+dual-Poisson. 2stackMLB is shadow-only. promoted=false.

## Status
- BBS isolate-skip already present on ks1-isolate-bbs-identity-20260911 (PR 713 draft) and isolate_unmatched path exists.
- No new official grades this cycle (n=250 locked rows, Brier 0.2375, new_grades=0).
- Empty slate (offseason). Official games=0, confirmed=0.

## Next safe research (shadow only)
- Chronological walk-forward on existing graded_ledger + locked rows.
- Failure taxonomy: one miss is not a retrain.
- Shadow attach of Elo/Markov/market-prior/GLM without touching KS1 p_home.

Do not train an official model. Do not promote. Do not merge without approval.
