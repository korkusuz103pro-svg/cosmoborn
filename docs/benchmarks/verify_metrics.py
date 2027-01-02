#!/usr/bin/env python3
"""Independent zero-dependency verifier for Cosmoborn v4.1.1 NASA JPL DE440 checkpoints and golden fixtures."""
import csv
import json
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
JSON_PATH = HERE / "jpl-de440-checkpoints.json"
CSV_PATH = HERE / "jpl-de440-checkpoints.csv"
EXAMPLES_DIR = ROOT / "examples"


def ang_diff_deg(a: float, b: float) -> float:
    d = abs((a % 360.0) - (b % 360.0))
    return 360.0 - d if d > 180.0 else d


def main() -> int:
    data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    rows = data["checkpoints"]
    summary = data["summary"]
    assert len(rows) >= 100, f"Expected >=100 checkpoints, got {len(rows)}"

    abs_arcmins = []
    for r in rows:
        diff_deg = ang_diff_deg(float(r["cosmobornLonDeg"]), float(r["jplLonDeg"]))
        recomp_arcmin = round(diff_deg * 60.0, 2)
        stored_arcmin = float(r["residualArcmin"])
        assert abs(recomp_arcmin - stored_arcmin) <= 0.02, (
            f"Mismatch at {r['epochId']} {r['body']}: recomp={recomp_arcmin} stored={stored_arcmin}"
        )
        abs_arcmins.append(recomp_arcmin)

    mae = round(sum(abs_arcmins) / len(abs_arcmins), 2)
    rmse = round(math.sqrt(sum(x * x for x in abs_arcmins) / len(abs_arcmins)), 2)
    mx = round(max(abs_arcmins), 2)

    assert abs(mae - float(summary["maeArcmin"])) <= 0.02, f"MAE mismatch: {mae} vs {summary['maeArcmin']}"
    assert abs(rmse - float(summary["rmseArcmin"])) <= 0.02, f"RMSE mismatch: {rmse} vs {summary['rmseArcmin']}"
    assert abs(mx - float(summary["maxArcmin"])) <= 0.02, f"MAX mismatch: {mx} vs {summary['maxArcmin']}"
    assert mae < 0.5, f"MAE threshold exceeded: {mae}' >= 0.5'"
    assert mx < 1.5, f"MAX threshold exceeded: {mx}' >= 1.5'"

    # CSV parity check
    with CSV_PATH.open("r", encoding="utf-8", newline="") as f:
        csv_rows = list(csv.DictReader(f))
    assert len(csv_rows) == len(rows), f"CSV row count mismatch: {len(csv_rows)} vs {len(rows)}"

    # Golden fixture numerical & house cusp check
    required_bodies = {"sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn", "uranus", "neptune"}
    fixtures = sorted(EXAMPLES_DIR.glob("*.json"))
    assert len(fixtures) >= 3, f"Expected >=3 golden fixtures, got {len(fixtures)}"
    for fp in fixtures:
        fx = json.loads(fp.read_text(encoding="utf-8"))
        lons = fx["longitudesDeg"]
        assert required_bodies.issubset(lons.keys()), f"{fp.name} missing bodies"
        for k, v in lons.items():
            assert isinstance(v, (int, float)) and 0.0 <= v < 360.0, f"{fp.name} invalid {k}={v}"
        cusps = fx["houseCuspsDeg"]
        assert len(cusps) == 12, f"{fp.name} must have 12 cusps"
        for i in range(12):
            span = (cusps[(i + 1) % 12] - cusps[i]) % 360.0
            assert 0.5 < span < 95.0, f"{fp.name} invalid cusp span H{i+1}={span:.2f}"

    print(
        f"VERIFY_METRICS_PASS: samples={len(rows)} mae={mae:.2f}' rmse={rmse:.2f}' "
        f"max={mx:.2f}' csv_rows={len(csv_rows)} fixtures={len(fixtures)}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
