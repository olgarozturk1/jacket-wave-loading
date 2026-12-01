"""Run the saved member scripts and summarise the report's Part 1 results.

Drag and inertia are maximised separately. The provisional mixed-limit
simultaneous totals in the individual scripts are deliberately not reported
here. No member-force model, limit, coefficient or resolution is changed.

Usage: python part1_results.py [--case all|wave|current|wave-current]
       python part1_results.py --json part1_results.json
"""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import argparse
import json
import runpy

import numpy as np
import matplotlib.pyplot as plt

from part1c_current_only import current_results, print_current_results

ROOT = Path(__file__).resolve().parent
# Stable row key, readable label, wave filename, wave-current filename.
MEMBERS = [
    ("column_fx", "Column Fx", "vertical_column_force_x_from_u.py", "vertical_column_force_x_from_u.py"),
    ("beam_y_fx", "Beam along y: Fx", "beam_along_y_force_x_from_u.py", "beam_along_y_force_x_from_u.py"),
    ("yellow_fx", "Yellow yz: Fx", "yellow_brace_yz_force_x_from_u.py", "yellow_diagonal_yz_force_x_from_u.py"),
    ("red", "Red xz", "red_brace_xz_forces_x_and_z.py", "red_diagonal_xz_forces_x_and_z.py"),
    ("beam_y_fz", "Beam along y: Fz", "beam_along_y_force_z_from_w.py", "beam_along_y_force_z_from_w.py"),
    ("beam_x_fz", "Beam along x: Fz", "beam_along_x_force_z_from_w.py", "beam_along_x_force_z_from_w.py"),
    ("yellow_fy", "Yellow yz: Fy", "yellow_brace_yz_force_y_from_w.py", "yellow_diagonal_yz_force_y_from_w.py"),
    ("yellow_fz", "Yellow yz: Fz", "yellow_brace_yz_force_z_from_w.py", "yellow_diagonal_yz_force_z_from_w.py"),
]


def run_member(path):
    """Execute an unmodified member script without opening plot windows."""
    previous_show = plt.show
    existing_figures = set(plt.get_fignums())
    try:
        plt.show = lambda *args, **kwargs: None
        with redirect_stdout(StringIO()):
            return runpy.run_path(str(path), run_name="__main__")
    finally:
        plt.show = previous_show
        for number in set(plt.get_fignums()) - existing_figures:
            plt.close(number)


def collect_results(with_current=False):
    folder = "wave and current" if with_current else "just wave"
    rows = []
    for key, label, wave_file, current_file in MEMBERS:
        filename = current_file if with_current else wave_file
        data = run_member(ROOT / folder / filename)
        if key in ("yellow_fy", "yellow_fz"):
            # These two scripts expose their histories inside main(), so use
            # their public function with exactly the same 100001-point grid.
            time = np.linspace(0, 2*np.pi/data["omega"], 100001, endpoint=False)
            fd, fi, total = data["forces"](data["x_brace"], time)
            components = [(key, label, fd, fi, total, time)]
        elif key == "red":
            # Check the agreed global origin, not just phase-insensitive peaks.
            for region in ("lower", "upper"):
                if not np.allclose(data["x_" + region],
                                   (30.0/42.0)*(data["z_" + region] + 35.0)):
                    raise ValueError(f"Unexpected red-diagonal origin in {filename}")
            components = [("red_f" + axis, label + ": F" + axis,
                           data["Fd_" + axis], data["Fi_" + axis],
                           data["Ft_" + axis], data["t_list"])
                          for axis in ("x", "z")]
        elif key.endswith("fz"):
            components = [(key, label, data["Fd_z"], data["Fi_z"],
                           data["Ftotal_z"], data["time"])]
        else:
            components = [(key, label, data["Fd"], data["Fi"],
                           data["Ftotal"], data["time"])]

        for row_key, name, fd, fi, total, time in components:
            if not (np.all(np.isfinite(fd)) and np.all(np.isfinite(fi))
                    and np.allclose(total, fd + fi)):
                raise ValueError(f"Non-finite or inconsistent force history in {filename}")
            row = dict(key=row_key, member=name, file=f"{folder}/{filename}",
                       phase_samples=len(time),
                       k_per_m=float(data["k"]), omega_rad_s=float(data["omega"]),
                       sigma_rad_s=float(data.get("sigma", data["omega"])))
            for term, values in (("drag", fd), ("inertia", fi)):
                row[term + "_max_kn"] = float(np.max(values)/1000)
                row[term + "_min_kn"] = float(np.min(values)/1000)
                row[term + "_abs_max_kn"] = float(np.max(np.abs(values))/1000)
            rows.append(row)
    return rows


def collect_wave_results():
    return collect_results(with_current=False)


def collect_wave_current_results():
    return collect_results(with_current=True)


def kc_diagnostics(force_rows, with_current=False):
    """Report definitions: oscillatory velocity amplitude, excluding mean current.

    Wave-only uses Tr=2*pi/0.628; Table 6 uses nominal T=10 s.
    Reference elevations are SWL for column/diagonals and -35 m for beams.
    These diagnostics do not replace force integration or alter member inputs.
    """
    first = force_rows[0]
    k, omega, sigma = (first[n] for n in ("k_per_m", "omega_rad_s", "sigma_rad_s"))
    period = 10.0 if with_current else 2*np.pi/omega
    a, d = 6.0, 40.0
    alpha = np.arctan2(42.0, 30.0)
    s, c = np.sin(alpha), np.cos(alpha)
    b = a*sigma/np.sinh(k*d)
    u0, w0 = b*np.cosh(k*d), b*np.sinh(k*d)
    ub, wb = b*np.cosh(k*5.0), b*np.sinh(k*5.0)
    amplitudes = [
        ("column_horizontal", "Column horizontal", u0, 4.0),
        ("beam_horizontal", "Lower y-beam horizontal", ub, 2.0),
        ("beam_vertical", "Lower beams vertical", wb, 2.0),
        ("yellow_horizontal", "Yellow horizontal", u0, 1.0),
        ("yellow_w_normal", "Yellow w-normal", c*w0, 1.0),
        ("red_u_normal", "Red u-normal only", s*u0, 1.0),
        ("red_combined_normal", "Red combined normal", np.hypot(s*u0, c*w0), 1.0),
    ]
    return [dict(key=key, member=name, amplitude_m_s=float(amp),
                 diameter_m=diameter, period_s=float(period), kc=float(amp*period/diameter))
            for key, name, amp, diameter in amplitudes]


def collect_all_results():
    wave = collect_wave_results()
    wave_current = collect_wave_current_results()
    return dict(wave=wave, current=current_results(), wave_current=wave_current,
                kc_wave=kc_diagnostics(wave),
                kc_wave_current=kc_diagnostics(wave_current, with_current=True))


def print_wave(rows):
    print("\nPART 1(a,b): WAVES ONLY — SEPARATE PEAK MAGNITUDES (kN)")
    print(f"{'Member / component':<24}{'max |Drag|':>14}{'max |Inertia|':>16}")
    for row in rows:
        print(f"{row['member']:<24}{row['drag_abs_max_kn']:>14.2f}"
              f"{row['inertia_abs_max_kn']:>16.2f}")


def print_wave_current(rows):
    print("\nPART 1(d): WAVES + FOLLOWING CURRENT — SIGNED EXTREMA (kN)")
    print(f"{'Member / component':<24}{'Drag max':>12}{'Drag min':>12}"
          f"{'Inertia max':>14}{'Inertia min':>14}")
    for row in rows:
        print(f"{row['member']:<24}{row['drag_max_kn']:>12.2f}{row['drag_min_kn']:>12.2f}"
              f"{row['inertia_max_kn']:>14.2f}{row['inertia_min_kn']:>14.2f}")
    print("Largest magnitude = max(positive maximum, abs(negative minimum)).")


def print_kc(rows, label):
    print(f"\n{label}: KC = oscillatory normal amplitude * period / diameter")
    print(f"Reference period = {rows[0]['period_s']:.8f} s; mean current excluded.")
    for row in rows:
        print(f"{row['member']:<30}{row['kc']:>8.2f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=("all", "wave", "current", "wave-current"), default="all")
    parser.add_argument("--json", type=Path, help="Also save calculated results as JSON")
    args = parser.parse_args()
    output = {}
    if args.case in ("all", "wave"):
        output["wave"] = collect_wave_results()
        output["kc_wave"] = kc_diagnostics(output["wave"])
        print_wave(output["wave"])
        print_kc(output["kc_wave"], "WAVE-ONLY")
    if args.case in ("all", "current"):
        output["current"] = current_results()
        print_current_results(output["current"])
    if args.case in ("all", "wave-current"):
        output["wave_current"] = collect_wave_current_results()
        output["kc_wave_current"] = kc_diagnostics(output["wave_current"], with_current=True)
        print_wave_current(output["wave_current"])
        print_kc(output["kc_wave_current"], "WAVE-CURRENT")
    print("\nCoordinates: front-left column at SWL is the origin; +z is upward.")
    print("Fixed component-specific limits are retained. See PART1_CHECK.md.")
    print("Mixed-limit simultaneous totals are working outputs, not report maxima.")
    print("Zero-load cases are listed separately in PART1_CHECK.md.")
    if args.json:
        args.json.write_text(json.dumps(output, indent=2) + "\n")
        print(f"Calculated results saved to {args.json}")
    return output


if __name__ == "__main__":
    main()
