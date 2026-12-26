# 2stackMLB Offseason Shadow Note 2026-12-26b

Champion remains KS1-LGB+dual-Poisson. 2stackMLB is shadow-only. Do not promote. Do not train an official model.

## Latest official grades (from ks1-nightly-51953421207)
- official Brier: 0.2375
- n: 250 locked/graded rows
- new_grades: 0
- status: no_new_final_grades
- Thin edge vs coin (Brier skill ~0.0125). Wait for more grades before any calibration judgment.

## Safe next research (shadow only)
- Chronological walk-forward on graded_ledger + locked rows already available.
- Failure taxonomy: one miss is not a retrain; classify by starter status, lineup confirmation, market disagreement.
- Shadow attach of Elo/Markov/market-prior/GLM continues under mlb/ks1/stack2mlb-shadow-v1/.

No SCHEMA changes. No p_home/lock/ledger rewrite. No workflow dispatch. No merge.
