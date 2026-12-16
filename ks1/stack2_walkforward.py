"""Shadow-only chronological walk-forward for 2stackMLB research.

Reads existing graded ledger only. Never trains, never writes p_home,
never mutates locks or ledgers. promoted=false.
"""
import json
from pathlib import Path


def walk_forward(ledger_path: Path):
    """Placeholder: split graded rows chronologically and report metrics.
    No model fit. No official path attachment.
    """
    if not ledger_path.exists():
        return {"status": "no_ledger", "n": 0}
    rows = json.loads(ledger_path.read_text())
    # Assume list of dicts with date, p_home, outcome
    graded = [r for r in rows if r.get("outcome") is not None]
    graded.sort(key=lambda r: r.get("date", ""))
    n = len(graded)
    return {
        "status": "ready_for_split",
        "n_graded": n,
        "note": "Implement time-based folds next. No training performed.",
        "promoted": False,
    }


if __name__ == "__main__":
    print(json.dumps(walk_forward(Path("graded_ledger.json"))))
