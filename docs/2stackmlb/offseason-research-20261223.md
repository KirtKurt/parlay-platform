# 2stackMLB offseason research 2026-12-23

Champion remains KS1-LGB+dual-Poisson. 2stackMLB is shadow-only. Do not promote. Do not train an official model.

BBS isolate-skip is committed on main (via #953). Safe for shadow research.

## Status
- Latest scheduled runs healthy (success ~hourly). No CRON_GAP.
- Slate empty (offseason, rows=0).
- Official Brier 0.2375 on n=250 locked rows; new_grades=0.

## Next safe research
- Walk-forward on graded_ledger + locked rows (shadow).
- Failure taxonomy update (one miss ≠ retrain).
- Shadow attach of Elo/Markov/market-prior/GLM without touching KS1 p_home.

No SCHEMA, lock, ledger, or p_home changes.
