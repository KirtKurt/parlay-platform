# KS1 BBS isolate-skip

Unmatched/ambiguous BBS events continue; official games without BBS go to exclusions (`missing_bbs_identity`). Duplicate BBS-to-one-game, schema change, and truncation stay hard errors.

Status 2026-12-02 ~18:25 UTC operator cycle:
- Latest scheduled run 46925851458 success (started 16:28:37Z, updated 16:42:58Z, ~14min). Artifacts: ks1-daily-46925851458, ks1-nightly-46925851458, ks1-loss-patterns, mlb-research-ingestion. Previous 46914308782 success.
- HEALTH=CRON_GAP: last attempt 16:28Z, now >110min later; expected hourly at :17; missing ~17:17 (and possibly 18:17). Do not start 24h watchdog.
- No recent failures. Isolate-skip already committed on this branch. bbs_degrade present. Do not merge without approval.
- PR 710 open non-draft (serving gates, SCHEMA extensions for p_lgb/pick_status/selection_reason). PR 711 draft (2stackMLB shadow-only). PR 712 closed/merged (watchdog; do not activate).
- ACCURACY available: official Brier 0.2375 / n=250 / new_grades=0 (from ks1-nightly report.json). ledger_rows=250. Status no_new_final_grades.
- Slate: predictions.parquet 0 rows (offseason / no official games). official_games=0, rows=0, confirmed_lineups=0, projected_lineups=0, bbs_matched_games=0, bbs_identity_exclusions=[]. NYY/NYM and CWS remain sits if present.
- Did not patch main. Did not merge. Did not rewrite p_home, locks, or ledgers. Did not dispatch workflow. Did not promote 2stackMLB. Did not start 24h watchdog.
- Champion remains KS1-LGB+dual-Poisson. 2stackMLB shadow-only.
- Next: safe 2stackMLB shadow research (walk-forward/failure taxonomy) only; no official train. Highest-value safe repair remains documenting health; isolate already done.

Do not merge without Kurt approval.
