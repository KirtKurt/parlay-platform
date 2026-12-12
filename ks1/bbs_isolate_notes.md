# KS1 BBS isolate-skip

Unmatched/ambiguous BBS events continue; official games without BBS go to exclusions (`missing_bbs_identity`). Duplicate BBS-to-one-game, schema change, and truncation stay hard errors.

Status 2026-12-12 ~10:15 UTC operator cycle:
- Latest scheduled run 48957328661 success (started 09:22:43Z, updated 09:29:02Z, ~6.3min). Artifacts: ks1-daily-48957328661, ks1-nightly-48957328661, ks1-loss-patterns, mlb-research-ingestion. Previous scheduled 48952216814 success. No CRON_GAP (last attempt ~53min ago; cron at :17).
- No recent failures. Isolate-skip already committed on this branch. bbs_degrade present. Do not merge without approval.
- PR 710 open non-draft (serving gates, SCHEMA extensions for p_lgb/pick_status/selection_reason). PR 711 draft (2stackMLB shadow-only). PR 712 closed/merged (watchdog; do not activate).
- ACCURACY: Brier 0.2375 / n=250 / new_grades=0 from nightly report.
- Slate: predictions.parquet 0 rows (offseason / no official games). NYY/NYM and CWS remain sits if present.
- Did not patch main. Did not merge. Did not rewrite p_home, locks, or ledgers. Did not dispatch workflow. Did not promote 2stackMLB. Did not start 24h watchdog.
- Champion remains KS1-LGB+dual-Poisson. 2stackMLB shadow-only.
- Next: safe 2stackMLB shadow research (walk-forward/failure taxonomy) only; no official train. Highest-value safe repair remains documenting health; isolate already done.

Do not merge without Kurt approval.
