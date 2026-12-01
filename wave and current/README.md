# Part 1(d): waves and current

We use these eight scripts to calculate individual-member forces with waves and a uniform following current. Table 7 reports the positive maximum and negative minimum of drag and inertia separately. Table 6 gives the oscillatory KC values.

## Calculation files

| File | Member and force component |
| --- | --- |
| [vertical_column_force_x_from_u.py](vertical_column_force_x_from_u.py) | Vertical column: horizontal x force |
| [beam_along_y_force_x_from_u.py](beam_along_y_force_x_from_u.py) | Beam along y: horizontal x force |
| [beam_along_y_force_z_from_w.py](beam_along_y_force_z_from_w.py) | Beam along y: vertical z force |
| [beam_along_x_force_z_from_w.py](beam_along_x_force_z_from_w.py) | Beam along x: vertical z force |
| [red_diagonal_xz_forces_x_and_z.py](red_diagonal_xz_forces_x_and_z.py) | Red x-z diagonal: horizontal x and vertical z forces |
| [yellow_diagonal_yz_force_x_from_u.py](yellow_diagonal_yz_force_x_from_u.py) | Yellow y-z diagonal: horizontal x force from u |
| [yellow_diagonal_yz_force_y_from_w.py](yellow_diagonal_yz_force_y_from_w.py) | Yellow y-z diagonal: horizontal y force from w |
| [yellow_diagonal_yz_force_z_from_w.py](yellow_diagonal_yz_force_z_from_w.py) | Yellow y-z diagonal: vertical z force from w |

## Run

From the repository root:

```sh
python -m pip install -r requirements.txt
python part1_results.py --case wave-current
```

Open a member script in Spyder to display its force histories. The console and plots use kN; a negative value means a force in the negative coordinate direction. The largest magnitude is the larger of the positive maximum and the absolute negative minimum.

## Wave-current model

We hold the local wave amplitude at 6 m, depth at 40 m and absolute frequency at 0.628 rad/s. A uniform current of 1.6 m/s follows the waves in +x. We solve

```text
sigma = omega - k*Uc
sigma² = g*k*tanh(k*d)
```

on the positive-intrinsic-frequency branch. This gives `k=0.03672575918 m⁻¹` and `sigma=0.56923878531 rad/s`. Wave velocity amplitudes use sigma; the inertia term uses linearised material acceleration, including advection by the current. The steady current enters the combined velocity used for drag.

Drag preserves its sign through `Vn*abs(Vn)`. The y-beam and yellow diagonal use separate normal-component drag. The red diagonal combines u and w in its in-plane normal velocity before evaluating drag.

Reference: [Thomas (1981), Wave-current interactions: an experimental and numerical study. Part 1. Linear waves](https://doi.org/10.1017/S0022112081000839).

## Coordinates and integration limits

The origin is the front-left column at SWL, with +z upwards. The front yellow diagonal has x=0. The red diagonal rises from `(x,z)=(0,-35)` to `(30,+7)`, giving `x=(30/42)*(z+35)`. Both have rise/span=42/30. The yellow scripts use the rounded length factor `dl/dz=1.23`; the red script uses `1/sin(alpha)`.

| Member | Drag limits | Inertia limits |
| --- | --- | --- |
| Column x | z=-40 to +6 m | Horizontal acceleration: -40 to 0 m |
| Yellow diagonal x | z=-35 to +6 m | Horizontal acceleration: -35 to 0 m |
| Yellow diagonal y and z from w | z=-35 to 0 m | Vertical acceleration: -35 to +6 m |
| Red diagonal x and z | Combined normal velocity: -35 to +6 m | Horizontal acceleration: -35 to 0 m; vertical acceleration: -35 to +6 m |
| Beam along y | Full 30 m at z=-35 m | Same member |
| Beam along x | x=0 to 30 m at z=-35 m | Same member |

We use fixed limits for the separate force peaks and extend linear kinematics above SWL where specified. The summary excludes total-load maxima because these component-dependent limits do not describe one instantaneous wetted member.

KC uses nominal T=10 s and the oscillatory normal-velocity amplitude, excluding the mean current. Force histories span `2*pi/omega`. The [calculation notes](../PART1_CHECK.md) contain the numerical grids, results and complete KC definitions. The [structure viewer](https://jacket-structure-viewer.y655375436.chatgpt.site/) shows the coordinate and projection conventions.
