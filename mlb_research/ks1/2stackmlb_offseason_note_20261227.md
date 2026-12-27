# 2stackMLB Shadow Offseason Note 2026-12-27

Champion remains KS1-LGB+dual-Poisson. 2stackMLB is shadow-only. promoted=false.

## Hourly status (UTC)
- Latest schedule run: 52180213426 success ~6m, artifacts ks1-daily / ks1-nightly present.
- In-progress: 52187163521.
- Cron hourly :17 intact. No CRON_GAP. No recent failures.
- BBS isolate_unmatched + missing_bbs_identity exclusions already on main.
- PR 710 open (SCHEMA extensions for gates). PR 711 draft (shadow). PR 712 closed. PR 713 draft (isolate, superseded on main).

## Accuracy / Slate
Offseason. ACCURACY=UNAVAILABLE (n=0 locked rows expected). Slate empty. NYY/NYM and CWS fights remain sits when active.

## Next safe research
Walk-forward on existing graded_ledger + locked rows. Failure taxonomy. Shadow attach only. Never train official model. Do not promote. Do not rewrite p_home/locks/ledgers.

Do not merge. Do not dispatch ingestion. Do not activate watchdog.
