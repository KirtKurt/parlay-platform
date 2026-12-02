# KS1 BBS isolate-skip

Unmatched/ambiguous BBS events continue; official games without BBS go to exclusions (`missing_bbs_identity`). Duplicate BBS-to-one-game, schema change, and truncation stay hard errors.

Status 2026-12-02 15:35 UTC operator cycle:
- Latest scheduled run 46914308782 in_progress (started 15:25:02Z). Previous completed schedule 46902996052 success (started 14:28:31Z, updated 14:48:43Z, ~20min). Artifacts: ks1-daily-46902996052, ks1-nightly-46902996052, ks1-loss-patterns, mlb-research-ingestion. No CRON_GAP. Recent schedule runs all success. No recent failures requiring isolate-skip.
- Isolate-skip already committed on this branch. bbs_degrade present. Do not merge without approval.
- PR 710 open non-draft (serving gates, SCHEMA extensions for p_lgb/pick_status/selection_reason). PR 711 draft (2stackMLB shadow-only). PR 712 closed/merged (watchdog; do not activate).
- ACCURACY available: official Brier 0.2375 / n=250 / new_grades=0 (from ks1-nightly report.json). ledger_rows=250. Status no_new_final_grades.
- Slate: predictions.parquet 0 rows (offseason / no official games). official_games=0, rows=0, confirmed_lineups=0, projected_lineups=0, bbs_matched_games=0, bbs_identity_exclusions=[]. NYY/NYM and CWS remain sits if present.
- Did not patch main. Did not merge. Did not rewrite p_home, locks, or ledgers. Did not dispatch workflow. Did not promote 2stackMLB. Did not start 24h watchdog.
- Champion remains KS1-LGB+dual-Poisson. 2stackMLB shadow-only.
- Next: safe 2stackMLB shadow research (walk-forward/failure taxonomy) only; no official train. Highest-value safe repair remains documenting health; isolate already done.

Do not merge without Kurt approval.
