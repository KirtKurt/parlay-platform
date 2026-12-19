# 2stackMLB shadow cycle 2026-12-12T17:20Z

promoted: false
champion: KS1-LGB+dual-Poisson
trained_official_model: false

Source: schedule run 48997192552 (success, started 16:23:10Z, ~14min). Artifacts ks1-daily-48997192552, ks1-nightly-48997192552. Not a ledger rewrite.

## Official champion metrics (read-only)
- official Brier: 0.23750452432767744
- logloss: 0.6682938749491157
- n graded locks: 250
- locked_rows admission: 251
- new_grades this tick: 0
- status: no_new_final_grades
- exclusion: 823490 no_bound_final (not rewritten)
- pick accuracy: 0.572 (143/250)
- Brier skill vs coin: 0.012495475672322565

## Slate
- date 2026-12-12 rows 0, confirmed_lineups 0, projected 0, official_games 0
- Off-season empty slate expected. NYY/NYM and CWS not present (sits if they appear).
- bbs_identity_exclusions: [] (no kill)

## Failure taxonomy
- No new grade, so no new miss bucket.
- Empty slate is not a model failure or retrain signal.
- Thin official edge is not promotion evidence.

## Gate
Do not promote. Do not train an official model. Do not patch KS1 p_home, locks, or ledgers. Isolate BBS remains on ks1-isolate-bbs-identity-20260911 / PR 713 draft.
