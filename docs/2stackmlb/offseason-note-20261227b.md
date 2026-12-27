# 2stackMLB Offseason Shadow Note 2026-12-27b

Champion remains KS1-LGB+dual-Poisson. 2stackMLB is shadow-only. No promotion. No official model training.

## Latest official metrics (from ks1-nightly-52165913310)
- Brier: 0.2375
- n: 250 locked/graded rows
- new_grades: 0
- status: no_new_final_grades

## BBS isolate
Branch ks1-isolate-bbs-identity-20260911 (PR 713 draft) already implements isolate_unmatched=True in bbs_assignments. Unmatched BBS continue; missing_bbs_identity -> exclusions. Duplicate BBS and schema/truncation remain hard errors. Safe for review.

## Next safe research
- Walk-forward on existing graded_ledger only (no refit).
- Failure taxonomy update from loss_trace if needed.
- Shadow attach of Elo/Markov only as non-authoritative diagnostics.

Do not rewrite KS1 p_home, locks, or ledgers. Do not dispatch ingestion. Do not merge without approval.
