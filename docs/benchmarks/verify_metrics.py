#!/usr/bin/env python3
"""Independently verify Cosmoborn v4.1.0 NASA JPL Horizons DE440 benchmark metrics.

Uses only Python 3 standard library. Does not require closed application source code.
"""

from __future__ import annotations

import csv
import json
import math
import pathlib
import sys


def wrapped_diff_deg(a: float, b: float) -> float:
    d = abs(a - b) % 360.0
    return 360.0 - d if d > 180.0 else d


def main() -> int:
    bench_dir = pathlib.Path(__file__).resolve().parent
    json_path = bench_dir / "jpl-de440-45-checkpoints.json"
    csv_path = bench_dir / "jpl-de440-45-checkpoints.csv"

    data = json.loads(json_path.read_text(encoding="utf-8"))
    summary = data["summary"]
    checkpoints = data["checkpoints"]

    arcmins: list[float] = []
    for cp in checkpoints:
        cp_diffs: list[float] = []
        for body_key, body in cp["bodies"].items():
            ref = float(body["reference"])
            comp = float(body["computed"])
            diff_arcmin = wrapped_diff_deg(comp, ref) * 60.0
            reported = float(body["diffArcmin"])
            if abs(diff_arcmin - reported) > 0.02:
                raise AssertionError(
                    f"Residual mismatch for {cp['id']}/{body_key}: computed={diff_arcmin:.4f}', reported={reported:.4f}'"
                )
            cp_diffs.append(diff_arcmin)
            arcmins.append(diff_arcmin)
        cp_max = max(cp_diffs)
        if abs(cp_max - float(cp["maxArcmin"])) > 0.02:
            raise AssertionError(f"Epoch max mismatch for {cp['id']}: {cp_max:.4f}' vs {cp['maxArcmin']}'")

    if len(arcmins) != int(summary["sampleCount"]) or len(arcmins) != 45:
        raise AssertionError(f"Expected 45 checkpoints, got {len(arcmins)}")

    mae = sum(arcmins) / len(arcmins)
    rmse = math.sqrt(sum(x * x for x in arcmins) / len(arcmins))
    mx = max(arcmins)

    assert abs(mae - float(summary["maeArcmin"])) <= 0.02, f"MAE mismatch: {mae:.4f} vs {summary['maeArcmin']}"
    assert abs(rmse - float(summary["rmseArcmin"])) <= 0.02, f"RMSE mismatch: {rmse:.4f} vs {summary['rmseArcmin']}"
    assert abs(mx - float(summary["maxArcmin"])) <= 0.02, f"MAX mismatch: {mx:.4f} vs {summary['maxArcmin']}"
    assert mx < float(summary["passThresholdArcmin"]), f"Max residual {mx:.2f}' exceeded threshold"

    with csv_path.open(encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    assert len(rows) == 45, f"Expected 45 CSV rows, got {len(rows)}"

    print(
        f"VERIFY_METRICS_PASS: samples={len(arcmins)} mae={mae:.2f}' rmse={rmse:.2f}' max={mx:.2f}' csv_rows={len(rows)}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
