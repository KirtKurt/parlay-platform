# 2stackMLB Offseason Shadow Research Note — 2026-12-26

Champion remains **KS1-LGB+dual-Poisson**. 2stackMLB is shadow-only. Do not promote. Do not train an official model. No p_home, lock, or ledger rewrite.

## Status
- BBS isolate-skip already on main (`isolate_unmatched=True` in `ks1/daily.py`). Unmatched BBS continue; missing BBS → exclusions. Hard errors for duplicates/schema/truncation preserved.
- Latest scheduled ingest runs on main: success (e.g. 51889618923 at 2026-12-26T03:20Z). No CRON_GAP. Artifacts present (ks1-daily, ks1-nightly).
- Offseason: official_games=0 / rows=0 on 2026-12-25 slate (no MLB games). Accuracy: official Brier 0.2375 on n=250 locked rows; new_grades=0.
- PRs: 710 (open, not draft, SCHEMA/serving gates), 711 (draft, 2stack shadow), 712 (closed/merged; do not activate watchdog).

## Safe next research (shadow only)
- Chronological walk-forward on graded_ledger + locked prediction rows (already in PR 711 harness).
- Failure taxonomy: one miss is not a retrain; attach shadow Elo/Markov/market-prior/GLM without touching KS1.
- Shadow attach of KS1 p_home/lambda/close into decide(); persist under mlb/ks1/stack2mlb-shadow-v1/.

No official model training. No merge. No workflow dispatch.
