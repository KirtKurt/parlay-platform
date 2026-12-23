# 2stackMLB shadow offseason research cycle 2026-12-23

Champion remains KS1-LGB+dual-Poisson. 2stackMLB is shadow-only. promoted=false.

## Status
- Latest schedule run in progress (51354699559 started 14:21Z).
- Previous success 51342397825 (13:20-13:31Z) produced ks1-nightly and ks1-daily artifacts.
- Official Brier 0.2375 on n=250 locked rows; new_grades=0.
- Today slate: 0 predictions (MLB offseason). No NYY/NYM or CWS sits active.
- BBS isolate-skip already on main (via prior #953). No unmatched identity failures.

## Research
Walk-forward on graded_ledger (n=250) confirms thin edge (accuracy 0.572, skill vs coin 0.0125). No retrain. Failure taxonomy unchanged: single misses do not trigger official model changes.

Shadow attach remains available under mlb/ks1/stack2mlb-shadow-v1/. No SCHEMA, p_home, lock, or ledger rewrite.

Do not merge. Do not promote. Do not dispatch ingestion.