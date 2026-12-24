"""Shadow-only chronological walk-forward for 2stackMLB.

Never trains an official model. Never rewrites KS1 p_home, locks, or ledgers.
Uses already-graded locks and existing shadow predictions only.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def brier(preds: list[float], outcomes: list[int]) -> float:
    if not preds:
        return float("nan")
    return sum((p - y) ** 2 for p, y in zip(preds, outcomes)) / len(preds)


def walk_forward(graded_rows: list[dict[str, Any]], min_train: int = 50) -> dict[str, Any]:
    """Expanding-window Brier on chronological graded locks. Shadow only."""
    rows = sorted(graded_rows, key=lambda r: r.get("game_date") or r.get("date") or "")
    results = []
    for i in range(min_train, len(rows)):
        train = rows[:i]
        test = rows[i]
        # Placeholder: use existing p_home if present; no new model fit
        p = float(test.get("p_home") or test.get("shadow_p_home") or 0.5)
        y = int(test.get("home_win") or 0)
        results.append({"idx": i, "p": p, "y": y, "brier_so_far": brier(
            [float(r.get("p_home") or 0.5) for r in rows[:i+1]],
            [int(r.get("home_win") or 0) for r in rows[:i+1]]
        )})
    overall = brier(
        [float(r.get("p_home") or 0.5) for r in rows],
        [int(r.get("home_win") or 0) for r in rows]
    )
    return {
        "n": len(rows),
        "overall_brier": overall,
        "windows": len(results),
        "status": "shadow_only_no_training",
        "note": "Do not promote. KS1 remains champion."
    }


if __name__ == "__main__":
    print(json.dumps({"status": "harness_ready", "usage": "load graded_ledger and call walk_forward"}))
