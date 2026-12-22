# 2stackMLB Shadow Offseason Note - 2026-12-22

Champion remains KS1-LGB+dual-Poisson. 2stackMLB is shadow-only. Do not promote. Never train an official model.

## Current KS1 Official Metrics (from run 51134923476)
- Brier: 0.2375
- n: 250 locked/graded
- new_grades: 0
- accuracy: 0.572
- status: no_new_final_grades

## Slate
Offseason. official_games=0, rows=0 in predictions.parquet. No confirmed or projected games. NYY/NYM and CWS sits irrelevant today.

## System
BBS isolate-skip already on main (per prior PR notes). No failed runs. Cron healthy (last schedule ~54 min ago). PR 710 open with SCHEMA extensions; PR 711 draft; PR 712 merged but watchdog not activated.

## Next safe research
Walk-forward, failure taxonomy, or shadow attach on 2stackMLB only.
