# 2stackMLB Shadow Offseason Note — 2026-12-22

Champion remains KS1-LGB+dual-Poisson. 2stackMLB is shadow-only. promoted=false.

## Status
- BBS identity isolation is already committed on main (isolate_unmatched=True; unmatched continue; missing_bbs to exclusions; hard fails on duplicate/schema/truncation). Tests in tests/ks1_phase5/test_bbs_identity_isolation.py.
- Latest scheduled ingestion: run 51108094297 in_progress (started 2026-12-22T16:21Z). Prior success 51094395838 (~14m).
- Slate 2026-12-22: 0 official games, 0 rows, 0 confirmed/projected lineups. Offseason.
- Accuracy: official Brier 0.23750452, n=250, new_grades=0. Thin edge; do not promote.
- PRs: 710 open (serving gates), 711 draft (2stack shadow), 712 merged (watchdog — do not activate).

## Next safe research
Walk-forward or failure taxonomy on graded_ledger + locked rows. Shadow attach only. No official model training. No SCHEMA change. No merge.

Do not rewrite KS1 p_home, locks, or ledgers.
