import csv
from typing import List, Dict, Any


def write_csv(path: str, rows: List[Dict[str, Any]]) -> None:
    if not rows:
        raise ValueError("No rows to write")

    normalized = []
    for r in rows:
        out = {}
        for k, v in r.items():
            out[k] = ", ".join(v) if isinstance(v, list) else v
        normalized.append(out)

    fieldnames = list(normalized[0].keys())
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(normalized)