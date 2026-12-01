# KS1 BBS isolate-skip

Unmatched/ambiguous BBS events continue; official games without BBS go to exclusions (`missing_bbs_identity`). Duplicate BBS-to-one-game, schema change, and truncation stay hard errors.

Status 2026-12-01 08:25 UTC operator cycle:
- Latest scheduled run 46599160025 success (started 07:32:14Z, updated 07:54:09Z, ~22min). Artifacts: ks1-daily-46599160025, ks1-nightly-46599160025, ks1-loss-patterns, mlb-research-ingestion. Previous 46592214616 success. No CRON_GAP. Recent schedule runs all success. No recent failures requiring isolate-skip.
- Isolate-skip already committed on this branch. bbs_degrade present. Do not merge without approval.
- PR 710 open non-draft (serving gates, SCHEMA extensions for p_lgb/pick_status). PR 711 draft (2stackMLB shadow-only). PR 712 closed/merged (watchdog; do not activate).
- ACCURACY=UNAVAILABLE: no graded_ledger in ks1-nightly artifact; predictions.parquet empty.
- Slate: predictions.parquet 0 rows (offseason / no official games). official_games=0, rows=0, confirmed_lineups=0, projected_lineups=0. NYY/NYM and CWS remain sits if present.
- Did not patch main. Did not merge. Did not rewrite p_home, locks, or ledgers. Did not dispatch workflow. Did not promote 2stackMLB. Did not start 24h watchdog.
- Champion remains KS1-LGB+dual-Poisson. 2stackMLB shadow-only.
- Next: safe 2stackMLB shadow research (walk-forward/failure taxonomy) only; no official train. Highest-value safe repair remains documenting health; isolate already done.

Do not merge without Kurt approval.
