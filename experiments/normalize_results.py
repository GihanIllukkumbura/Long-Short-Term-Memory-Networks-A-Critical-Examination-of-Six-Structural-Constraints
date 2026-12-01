"""Normalise result metadata written before the copy-length fix.

The first copy runs recorded the parser's default --seq-len (750) even though the
Copy Memory task uses 61 positions.  This script corrects the metadata in place;
it does not alter any measured value.
"""
from __future__ import annotations

import json
from pathlib import Path

RES = Path(__file__).resolve().parent / "results"
COPY_LEN = 61


def fix(path: Path):
    data = json.loads(path.read_text(encoding="utf-8"))
    changed = False

    def touch(rec):
        nonlocal changed
        if rec.get("task") == "copy" and rec.get("seq_len") != COPY_LEN:
            rec["seq_len"] = COPY_LEN
            return True
        return False

    if isinstance(data, list):
        for rec in data:
            changed |= touch(rec)
    elif isinstance(data, dict):
        changed |= touch(data)
    if changed:
        path.write_text(json.dumps(data, indent=2), encoding="utf-8")
        print("fixed", path.name)


if __name__ == "__main__":
    for p in sorted(RES.glob("*.json")):
        fix(p)
    # Add the global-accuracy range to summaries written before the field existed.
    for sp in sorted(RES.glob("*_summary.json")):
        data = json.loads(sp.read_text(encoding="utf-8"))
        rp = RES / (sp.name.replace("_summary.json", "_runs.json"))
        if rp.exists() and "global_accuracy_mean" in data:
            runs = json.loads(rp.read_text(encoding="utf-8"))
            vals = [r["global_accuracy"] for r in runs if "global_accuracy" in r]
            if vals:
                data["global_accuracy_min"] = float(min(vals))
                data["global_accuracy_max"] = float(max(vals))
                sp.write_text(json.dumps(data, indent=2), encoding="utf-8")
                print("augmented", sp.name)
