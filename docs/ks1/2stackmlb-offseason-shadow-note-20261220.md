# 2stackMLB Offseason Shadow Note 2026-12-20

Champion remains KS1-LGB+dual-Poisson. 2stackMLB is shadow-only. Do not promote. Do not train an official model. No p_home, lock, or ledger rewrite.

## Current official metrics (from nightly artifact 50662451734)
- official Brier: 0.2375
- n: 250 locked graded rows
- new_grades: 0
- status: no_new_final_grades
- Thin edge vs coin (Brier skill ~0.0125). Wait for more grades before any calibration judgment.

## Today slate (2026-12-20)
- predictions.parquet / csv: 0 rows
- Offseason: no confirmed or projected games
- NYY/NYM and CWS fights remain sits when games return

## Research
- BBS isolate-skip already on main (isolate_unmatched=True in ks1/daily.py).
- Safe next: chronological walk-forward on graded_ledger + locked rows, or failure taxonomy of the 250 grades.
- Shadow attach of Elo/Markov/market-prior/GLM continues under mlb/ks1/stack2mlb-shadow-v1/ only.
- No SCHEMA change. No merge of this note required.

Generated autonomously. Draft only.
