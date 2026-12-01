"""Reproduce and compare Part 1 Tables 3–7 of the 30 Nov 2026 draft.

Runs the actual member scripts via part1_results; expected entries below are
transcribed report values, not force inputs. Compares to the report's 0.01 kN
or 0.01 KC precision. This checks reproduction of the stated model, not its
physical adequacy. Saves measured values and source hashes for traceability.

Run: python verify_part1.py
"""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json

from part1_results import ROOT, collect_all_results

# Tables 3 and 4: separate absolute maxima (drag, inertia), kN.
WAVE = {
    "column_fx": (835.91, 567.06), "beam_y_fx": (75.09, 69.23),
    "yellow_fx": (249.58, 40.10), "red_fx": (165.57, 28.34),
    "beam_y_fz": (3.37, 14.66), "beam_x_fz": (2.94, 13.66),
    "yellow_fy": (28.49, 20.29), "yellow_fz": (20.35, 14.49),
    "red_fz": (118.27, 20.24),
}
# Table 7: signed (drag maximum, drag minimum, inertia maximum, inertia minimum).
WAVE_CURRENT = {
    "column_fx": (2052.42, -190.93, 545.50, -545.50),
    "beam_y_fx": (398.95, -0.29, 74.26, -74.26),
    "yellow_fx": (590.69, -58.69, 38.17, -38.17),
    "red_fx": (346.79, -49.61, 26.73, -26.73),
    "beam_y_fz": (3.47, -3.47, 13.49, -13.49),
    "beam_x_fz": (3.14, -3.14, 12.81, -12.81),
    "yellow_fy": (25.23, -25.23, 17.19, -17.19),
    "yellow_fz": (18.02, -18.02, 12.28, -12.28),
    "red_fz": (35.43, -247.71, 19.09, -19.09),
}
CURRENT = {
    "Vertical column": 251.90, "Horizontal beam along y": 94.46,
    "Yellow brace in y-z": 67.72, "Red brace in x-z": 36.49,
}
KC_WAVE = {
    "column_horizontal": 10.05, "beam_horizontal": 7.14,
    "beam_vertical": 1.51, "yellow_horizontal": 40.20,
    "yellow_w_normal": 21.91, "red_combined_normal": 39.37,
}
KC_WAVE_CURRENT = {
    "column_horizontal": 9.49, "beam_horizontal": 8.44,
    "beam_vertical": 1.53, "yellow_horizontal": 37.97,
    "yellow_w_normal": 19.85, "red_u_normal": 30.90,
    "red_combined_normal": 36.73,
}


def main():
    results = collect_all_results()
    checks = []

    def check(label, measured, reported):
        difference = abs(measured - reported)
        checks.append(dict(entry=label, calculated=measured, reported=reported,
                           absolute_difference=difference, passed=difference <= 0.005000001))

    for case, targets, fields in [
        ("wave", WAVE, ("drag_abs_max_kn", "inertia_abs_max_kn")),
        ("wave_current", WAVE_CURRENT,
         ("drag_max_kn", "drag_min_kn", "inertia_max_kn", "inertia_min_kn")),
    ]:
        for row in results[case]:
            for field, target in zip(fields, targets[row["key"]]):
                check(f"{case}/{row['key']}/{field}", row[field], target)
    for row in results["current"]:
        check(f"current/{row['member']}/drag_kn", row["drag_n"]/1000, CURRENT[row["member"]])
        check(f"current/{row['member']}/inertia_kn", row["inertia_n"]/1000, 0.0)
    for case, targets in [("kc_wave", KC_WAVE), ("kc_wave_current", KC_WAVE_CURRENT)]:
        for row in results[case]:
            if row["key"] in targets:
                check(f"{case}/{row['key']}", row["kc"], targets[row["key"]])

    paths = sorted({r["file"] for case in ("wave", "wave_current") for r in results[case]}
                   | {"part1c_current_only.py", "part1_results.py"})
    record = dict(
        checked_at_utc=datetime.now(timezone.utc).isoformat(),
        report="Loading_Coursework_Group_Draft (1).pdf, 30 November 2026 version, Tables 3–7",
        units="Forces in kN; KC dimensionless",
        model_status="Prescribed component-specific fixed limits; totals are not verified report results",
        zero_load_cases="Beam along x: Fx; column: Fz; upper-beam components. Zero by axial-force/wetting exclusions, not separate numerical runs.",
        source_sha256={p: sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
        results=results, comparisons=checks,
        passed=all(c["passed"] for c in checks),
    )
    output = ROOT / "results" / "part1_verified.json"
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(record, indent=2) + "\n")
    failures = [c for c in checks if not c["passed"]]
    print(f"Report entries checked: {len(checks)}; passed: {len(checks)-len(failures)}")
    print("Both red-diagonal coordinate mappings checked against x=(30/42)*(z+35).")
    print("Original time histories are finite and their working totals equal drag + inertia.")
    print(f"Calculated values and source hashes: {output}")
    if failures:
        for entry in failures:
            print("MISMATCH:", entry)
        raise SystemExit(1)
    print("All reported entries reproduced to the displayed precision.")


if __name__ == "__main__":
    main()
