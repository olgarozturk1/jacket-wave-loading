# Part 1 calculation notes

We calculate drag, inertia and KC for individual jacket members in waves, current, and combined waves and current. This page records the files, coordinates, fixed integration limits and numerical settings used for Tables 3–7 of our report.

The main entry point is [part1_results.py](part1_results.py). It runs the member calculations and prints the separate force extrema and KC values. Part 2's whole-jacket calculation is in [jacket-load-explorer](https://github.com/olgarozturk1/jacket-load-explorer).

## Reproduce the results

From the repository root:

```sh
python -m pip install -r requirements.txt
python part1_results.py
```

The summary executes the member scripts without opening plot windows. Options are `--case wave`, `--case current`, `--case wave-current` and `--json output.json`. Individual scripts also display force-history plots. The optional result-comparison script is described at the end of this page.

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
- **Zero rows:** the x-aligned beam's x flow and the column's z flow are axial, and we exclude axial drag/inertia. The upper-beam undersides only touch the maximum linear crest, giving zero wetted area in this baseline model.
- In Part 2 we sum signed member loads at the same instant before searching for the jacket maximum. We do not add the separate Part 1 maxima.

## Separate force extrema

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

The water depth is d=40 m and the seabed is z=-40 m. Lower beams and diagonal feet are at z=-35 m. Upper diagonal attachments are at z=+7 m, giving rise/span=42/30.

The global origin is the front-left column at SWL. The rising red diagonal is `(x,z)=(0,-35)` to `(30,+7)`, so **x=(30/42)(z+35)** in both wave-only and wave-current scripts. Its SWL crossing is at x=25 m. The falling front yellow diagonal is at x=0 and runs from `(0,0,+7)` to `(0,30,-35)`. Positive z is upwards.

Phase is `theta=omega*t-k*x`; the global reference is `phi=omega*t` at x=0. A change of origin shifts the reported reference phase while preserving full-cycle force extrema.

| Contribution | Drag interval in z (m) | Inertia interval in z (m) |
|---|---|---|
| Column, horizontal u | -40 to +6 | -40 to 0 |
| Yellow diagonal, horizontal u | -35 to +6 | -35 to 0 |
| Yellow diagonal, normal contribution from w | -35 to 0 | -35 to +6 |
| Red diagonal, combined normal velocity | -35 to +6 | ax: -35 to 0; az: -35 to +6 |

The lower y-beam is at z=-35 and x=0: its uniform line load is multiplied by its 30 m length. The lower x-beam is at z=-35 and is integrated over x=0 to 30 m. We use `dl=dz/sin(alpha)` for the red diagonal and the rounded `dl/dz=1.23` for the wave and wave-current yellow scripts. Current-only uses the exact submerged diagonal length `35/sin(alpha)`.

Wave-only uses a=6 m, k=0.043 /m, omega=0.628 rad/s. Wave-current holds the same local amplitude and absolute frequency, adds Uc=1.6 m/s in +x, and solves `(omega-k*Uc)^2=g*k*tanh(k*d)` on the positive-intrinsic-frequency branch. The scripts use 100 bisection iterations, giving k=0.03672575917955834 /m and sigma=0.5692387853127067 rad/s. Velocity amplitudes use `a*sigma`; inertia uses the linearised material acceleration with an additional sigma factor. The uniform steady current contributes to drag but not directly to inertia.

Drag is signed (`Vn*abs(Vn)`). We use the separate normal-component approximation for the y-beam and yellow diagonal. The red diagonal combines u and w in the same normal direction before evaluating drag.

For the front yellow diagonal, the positive normal in its plane is `(0,sin(alpha),cos(alpha))`. Vertical wave motion gives normal velocity `w*cos(alpha)`. Its normal force resolves as `Fy=Fn*sin(alpha)` and `Fz=Fn*cos(alpha)`; this contribution has no x component. Horizontal velocity u is already normal to this diagonal and produces Fx. We evaluate these two normal directions separately, neglecting coupling through the resultant normal speed. A coupled vector-drag law would include w in the speed multiplying the x-directed velocity, even though the w-only force has no x projection.

For the red diagonal, the in-plane normal is `(sin(alpha),0,-cos(alpha))`. The combined normal velocity is `u*sin(alpha)-w*cos(alpha)`. We calculate its signed normal drag before resolving it into x and z components.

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

## Numerical settings

Spatial integration uses the composite trapezoidal rule, either pairwise sums or endpoint half-weights. The same settings apply to wave and wave-current scripts.

| Member calculation | Spatial grid points | Phase samples over one full cycle |
|---|---|---:|
| Column Fx | 20,001 on each of drag and inertia intervals | 20,001, including both endpoints |
| Lower y-beam Fx/Fz | Uniform along beam: multiply by 30 m | 20,001, including both endpoints |
| Lower x-beam Fz | 4,001 along x=0 to 30 m | 8,001, including both endpoints |
| Red diagonal Fx/Fz | 4,001 on -35 to 0; 2,001 on 0 to +6 | 8,000, endpoint excluded |
| Yellow diagonal Fx | 4,001 on each interval | 8,001, including both endpoints |
| Yellow diagonal Fy/Fz | 20,001 on each interval | 100,001, endpoint excluded |

We obtain extrema from the sampled histories. The coarsest phase spacing is 0.045 degrees. The saved result comparisons test agreement at the table's printed precision; they are not a full convergence or model-uncertainty study.

## Interpretation of the fixed limits

The report and summary give separate drag and inertia extrema. Individual scripts also display `Fd+Fi` histories and phases, but the component-specific cutoffs do not represent one common instantaneous wetted member. We therefore do not use these histories as physical total-load maxima.

At the yellow-brace crest, w=0 and vertical acceleration points downward. The fixed +6 m inertia integral gives -20.29 kN in y and -14.49 kN in z for waves alone. The positive half-cycle peaks have equal magnitude in this fixed-limit model, but at the trough they include an artificially wetted region above the true surface. Reporting peak magnitudes does not remove that limitation.

Part 2 uses the instantaneous local waterline for both drag and inertia, so it is a different wetting model. The structure viewer illustrates geometry and projections; it does not calculate load maxima.

## Result checks

From the repository root, `python verify_part1.py` runs all 16 member scripts, compares 75 force/KC entries with the report values, and saves [the results and source hashes](results/part1_verified.json). The saved run agrees with the report's displayed precision. Expected values in the check script are comparison targets, not inputs to the force calculations.

The checks also confirm finite force histories, `Fd+Fi` arithmetic and the red-diagonal coordinate mapping. Agreement with the report is a numerical consistency check under the assumptions above, rather than independent validation of the physical model.
