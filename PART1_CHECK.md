# Part 1 report-to-code check

Checked **1 December 2026** against Tables 3–7 in `Loading_Coursework_Group_Draft (1).pdf` (the 30 November draft; PDF pages 7–10, printed pages 5–8). All 16 member scripts were executed. Their separate drag/inertia extrema, four current-only calculations and explicitly defined KC diagnostics reproduce **all 75 checked entries to the report's displayed precision**. The zero-load rows follow the model exclusions described below.

This is a reproduction check of the group's stated model. It does not establish that fixed-limit extrapolated linear loads equal loads integrated to the instantaneous water surface. **No integration limit, drag model, inertia coefficient or acceleration convention was changed in this check.**

## Reproduce the results

From the repository root:

```sh
python -m pip install -r requirements.txt
python part1_results.py
python verify_part1.py
```

The summary executes the member scripts without opening their plot windows. Options are `--case wave`, `--case current`, `--case wave-current` and `--json output.json`. Run an individual member script to see its plots. The verifier saves calculated values, comparisons and source hashes in [results/part1_verified.json](results/part1_verified.json). Expected report entries in `verify_part1.py` are comparison targets; they are never substituted into the force calculations.

## Report tables and source files

| Report row | Tables 3–4: wave-only source | Table 7: wave-current source |
|---|---|---|
| Column, Fx | [column](just%20wave/vertical_column_force_x_from_u.py) | [column](wave%20and%20current/vertical_column_force_x_from_u.py) |
| Lower beam along y, Fx | [y-beam horizontal](just%20wave/beam_along_y_force_x_from_u.py) | [y-beam horizontal](wave%20and%20current/beam_along_y_force_x_from_u.py) |
| Lower beam along y, Fz | [y-beam vertical](just%20wave/beam_along_y_force_z_from_w.py) | [y-beam vertical](wave%20and%20current/beam_along_y_force_z_from_w.py) |
| Lower beam along x, Fz | [x-beam vertical](just%20wave/beam_along_x_force_z_from_w.py) | [x-beam vertical](wave%20and%20current/beam_along_x_force_z_from_w.py) |
| Red x-z diagonal, Fx and Fz | [red diagonal](just%20wave/red_brace_xz_forces_x_and_z.py) | [red diagonal](wave%20and%20current/red_diagonal_xz_forces_x_and_z.py) |
| Yellow y-z diagonal, Fx | [yellow horizontal from u](just%20wave/yellow_brace_yz_force_x_from_u.py) | [yellow horizontal from u](wave%20and%20current/yellow_diagonal_yz_force_x_from_u.py) |
| Yellow y-z diagonal, Fy | [yellow y from w](just%20wave/yellow_brace_yz_force_y_from_w.py) | [yellow y from w](wave%20and%20current/yellow_diagonal_yz_force_y_from_w.py) |
| Yellow y-z diagonal, Fz | [yellow z from w](just%20wave/yellow_brace_yz_force_z_from_w.py) | [yellow z from w](wave%20and%20current/yellow_diagonal_yz_force_z_from_w.py) |

- **Table 5:** [part1c_current_only.py](part1c_current_only.py) evaluates the four nonzero current-only horizontal loads. Steady uniform current has zero inertia here.
- **KC in Tables 3, 4 and 6:** `kc_diagnostics` in [part1_results.py](part1_results.py) evaluates the report's reference normal-velocity amplitudes. Details are below.
- **Zero rows:** the x-aligned beam's x flow and the column's z flow are axial, and axial drag/inertia are excluded. The upper-beam undersides only touch the maximum linear crest; upper-beam loads are excluded in this baseline. These zeros are model consequences, not omitted nonzero numerical cases.
- The independent whole-jacket direction/phase search in Part 2 is a separate calculation; these individual member maxima must not be added to obtain the jacket maximum.

## Verified separate extrema

Wave-only entries below are `max(abs(force))` over a complete cycle. Each term is maximised separately; these are not simultaneous drag and inertia values.

| Member/component | Max absolute drag (kN) | Max absolute inertia (kN) |
|---|---:|---:|
| Column Fx | 835.91 | 567.06 |
| Lower y-beam Fx | 75.09 | 69.23 |
| Yellow diagonal Fx | 249.58 | 40.10 |
| Yellow diagonal Fy | 28.49 | 20.29 |
| Red diagonal Fx | 165.57 | 28.34 |
| Lower y-beam Fz | 3.37 | 14.66 |
| Lower x-beam Fz | 2.94 | 13.66 |
| Yellow diagonal Fz | 20.35 | 14.49 |
| Red diagonal Fz | 118.27 | 20.24 |

Current-only Fx: column **251.90 kN**, lower y-beam **94.46 kN**, yellow diagonal **67.72 kN**, red diagonal **36.49 kN**. All inertia entries are zero.

Wave-current entries preserve signs. In particular, the red diagonal's largest vertical drag is **247.71 kN downwards**, not its 35.43 kN positive maximum.

| Member/component | Drag max (kN) | Drag min (kN) | Inertia max (kN) | Inertia min (kN) |
|---|---:|---:|---:|---:|
| Column Fx | 2052.42 | -190.93 | 545.50 | -545.50 |
| Lower y-beam Fx | 398.95 | -0.29 | 74.26 | -74.26 |
| Yellow diagonal Fx | 590.69 | -58.69 | 38.17 | -38.17 |
| Red diagonal Fx | 346.79 | -49.61 | 26.73 | -26.73 |
| Lower y-beam Fz | 3.47 | -3.47 | 13.49 | -13.49 |
| Lower x-beam Fz | 3.14 | -3.14 | 12.81 | -12.81 |
| Yellow diagonal Fy | 25.23 | -25.23 | 17.19 | -17.19 |
| Yellow diagonal Fz | 18.02 | -18.02 | 12.28 | -12.28 |
| Red diagonal Fz | 35.43 | -247.71 | 19.09 | -19.09 |

## Limits, coordinate origin and kinematics

The seabed is z=-40 m; the lower beams/diagonal feet are z=-35 m. Upper diagonal attachments are z=+7 m, giving rise/span=42/30. Depth d must remain **40 m**, not 35 m.

The global origin is the front-left column at SWL. The rising red diagonal is `(x,z)=(0,-35)` to `(30,+7)`, so **x=(30/42)(z+35)** in both wave-only and wave-current scripts. Its SWL crossing is at x=25 m. The falling front yellow diagonal is at x=0 and runs from `(0,0,+7)` to `(0,30,-35)`. Positive z is upwards.

Phase is `theta=omega*t-k*x`; the global reference is `phi=omega*t` at x=0. Moving the origin changes the reported reference phase, not the full-cycle force extrema. The former red-only `x=(30/42)*z` reference is no longer used. Both red-diagonal coordinate maps are checked by the summary runner.

| Contribution | Drag interval in z (m) | Inertia interval in z (m) |
|---|---|---|
| Column, horizontal u | -40 to +6 | -40 to 0 |
| Yellow diagonal, horizontal u | -35 to +6 | -35 to 0 |
| Yellow diagonal, normal contribution from w | -35 to 0 | -35 to +6 |
| Red diagonal, combined normal velocity | -35 to +6 | ax: -35 to 0; az: -35 to +6 |

The lower y-beam is at z=-35 and x=0: its uniform line load is multiplied by its 30 m length. The lower x-beam is at z=-35 and is integrated over x=0 to 30 m. The red diagonal uses exact `dl=dz/sin(alpha)`; wave and wave-current yellow scripts retain the agreed rounded `dl/dz=1.23`. Current-only uses the exact submerged diagonal length `35/sin(alpha)`.

Wave-only uses a=6 m, k=0.043 /m, omega=0.628 rad/s. Wave-current holds the same local amplitude and absolute frequency, adds Uc=1.6 m/s in +x, and solves `(omega-k*Uc)^2=g*k*tanh(k*d)` on the positive-intrinsic-frequency branch. The scripts use 100 bisection iterations, giving k=0.03672575917955834 /m and sigma=0.5692387853127067 rad/s. Velocity amplitudes use `a*sigma`; inertia uses the linearised material acceleration with an additional sigma factor. The uniform steady current contributes to drag but not directly to inertia.

Drag is signed (`Vn*abs(Vn)`). The separate normal-component approximation for the y-beam and yellow diagonal is retained. The red diagonal combines u and w in the same normal direction before evaluating drag. Full vector-speed coupling between independent normal directions is not used.

## KC definitions

`KC=normal oscillatory velocity amplitude * reference period / D`. Reference elevations are z=0 for columns and diagonals, z=-35 m for lower beams. Write U and W for horizontal and vertical wave-velocity amplitudes, and s=sin(alpha), c=cos(alpha).

| Member/contribution | Reference amplitude | Wave-only KC | Wave-current KC |
|---|---|---:|---:|
| Column horizontal, D=4 m | U(0) | 10.05 | 9.49 |
| Lower y-beam horizontal, D=2 m | U(-35) | 7.14 | 8.44 |
| Lower beams vertical, D=2 m | W(-35) | 1.51 | 1.53 |
| Yellow horizontal, D=1 m | U(0) | 40.20 | 37.97 |
| Yellow w-normal, D=1 m | c W(0) | 21.91 | 19.85 |
| Red u-normal diagnostic, D=1 m | s U(0) | 32.71 | 30.90 |
| Red combined normal, D=1 m | sqrt((s U(0))²+(c W(0))²) | 39.37 | 36.73 |

Wave-only uses `Tr=2*pi/0.628=10.005072... s`. Following the report's explicit Table 6 convention, wave-current KC uses nominal T=10 s and **excludes the steady current** from the oscillatory amplitude. The wave-current force histories still cover `2*pi/omega`. Steady current alone has no finite wave-period KC. The red u-only diagnostic is not the combined-normal KC used in Tables 3–4.

## Actual numerical settings

Spatial integration uses the composite trapezoidal rule, either pairwise sums or endpoint half-weights. The same settings apply to wave and wave-current scripts.

| Member calculation | Spatial grid points | Phase samples over one full cycle |
|---|---|---:|
| Column Fx | 20,001 on each of drag and inertia intervals | 20,001, including both endpoints |
| Lower y-beam Fx/Fz | Uniform along beam: multiply by 30 m | 20,001, including both endpoints |
| Lower x-beam Fz | 4,001 along x=0 to 30 m | 8,001, including both endpoints |
| Red diagonal Fx/Fz | 4,001 on -35 to 0; 2,001 on 0 to +6 | 8,000, endpoint excluded |
| Yellow diagonal Fx | 4,001 on each interval | 8,001, including both endpoints |
| Yellow diagonal Fy/Fz | 20,001 on each interval | 100,001, endpoint excluded |

These are sampled extrema, not a continuous optimiser. The coarsest phase spacing is 0.045 degrees. The audit checks reproduction of the printed table precision; it is not a full convergence or physical-model uncertainty study.

## What is not verified as a final report result

Individual scripts still display working `Fd+Fi` histories and phases. Their arithmetic is checked, but **the report-facing summary omits total-force maxima and associated phases** because the prescribed component-specific cutoffs do not represent one common instantaneous wetted member. They must not be presented as fully assessed physical total-load maxima.

At the yellow-brace crest, w=0 and vertical acceleration points downward. The fixed +6 m inertia integral therefore gives -20.29 kN in y and -14.49 kN in z for waves alone. The positive half-cycle peaks have equal magnitude in this fixed-limit model, but at the trough they include an artificially wetted region above the true surface. Reporting peak magnitudes does not remove that limitation. Any moving-waterline comparison must be computed as a separate, explicitly labelled model.

The structure viewer is a geometry/projection aid, not the force solver or an independent numerical validation. None of these checks establishes consistency with Part 2's moving-waterline model; the report should state that modelling difference explicitly.
