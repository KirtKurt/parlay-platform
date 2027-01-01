# 2stackMLB offseason status 2027-01-01

Champion remains KS1-LGB+dual-Poisson. 2stackMLB is shadow-only. Do not promote. Do not train an official model.

## Hourly health (main)
- Latest scheduled run 53179719976 (2027-01-01T18:20:54Z): success, ~8.5 min.
- Artifacts: ks1-daily, ks1-nightly, mlb-research-ingestion, ks1-loss-patterns present.
- No CRON_GAP. No failed runs in recent schedule.
- Official Brier 0.2375 on n=250 graded locks; new_grades=0.
- Today slate (2027-01-01): 0 rows, 0 official games, empty parquet. Off-season. No NYY/NYM/CWS games.

## BBS isolate
Branch ks1-isolate-bbs-identity-20260911 (PR 713 draft) already contains isolate-skip for unmatched/ambiguous BBS and degrade for 5xx/429. Official games without BBS go to exclusions. Hard errors preserved. No SCHEMA/p_home/lock/ledger changes. Not merged.

## Next safe research (2stackMLB only)
Walk-forward on existing graded_ledger + locked rows, or failure taxonomy / shadow attach. Never train or promote an official model. No dispatch of mlb-research-ingestion.yml.

## PRs
- 710 open (serving gates; SCHEMA extensions; do not merge without review).
- 711 draft (2stackMLB shadow).
- 712 merged (watchdog; do not activate).
- 713 draft (BBS isolate).
