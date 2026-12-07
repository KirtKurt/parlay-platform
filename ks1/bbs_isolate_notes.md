# KS1 BBS isolate-skip

Unmatched/ambiguous BBS events continue; official games without BBS go to exclusions (`missing_bbs_identity`). Duplicate BBS-to-one-game, schema change, and truncation stay hard errors.

Status 2026-12-07 ~20:17 UTC operator cycle:
- Latest scheduled run 47890059451 success (started 18:23:31Z, updated 18:42:57Z, ~19min). Artifacts: ks1-daily-47890059451, ks1-nightly-47890059451, ks1-loss-patterns, mlb-research-ingestion. Previous scheduled 47877525033 success. Queued workflow_dispatch 47900385789 at 19:24:18Z.
- HEALTH=CRON_GAP: last scheduled attempt 18:23Z, now ~114min later; expected hourly ~:20-:23; no completed scheduled since. Do not start 24h watchdog.
- No recent failures. Isolate-skip already committed on this branch. bbs_degrade present. Do not merge without approval.
- PR 710 open non-draft (serving gates, SCHEMA extensions for p_lgb/pick_status/selection_reason). PR 711 draft (2stackMLB shadow-only). PR 712 closed/merged (watchdog; do not activate).
- ACCURACY=UNAVAILABLE or prior: previous cycle Brier 0.2375 / n=250 / new_grades=0. Current slate 0 rows (offseason).
- Slate: predictions.parquet 0 rows (offseason / no official games). NYY/NYM and CWS remain sits if present.
- Did not patch main. Did not merge. Did not rewrite p_home, locks, or ledgers. Did not dispatch workflow. Did not promote 2stackMLB. Did not start 24h watchdog.
- Champion remains KS1-LGB+dual-Poisson. 2stackMLB shadow-only.
- Next: safe 2stackMLB shadow research (walk-forward/failure taxonomy) only; no official train. Highest-value safe repair remains documenting health; isolate already done.

Do not merge without Kurt approval.
