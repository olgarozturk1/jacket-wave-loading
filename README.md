# Jacket wave loading

Python calculations and an interactive jacket structure viewer developed for our fluid-loading coursework.

**[Open the interactive structure viewer](https://jacket-structure-viewer.y655375436.chatgpt.site)**

## Waves only: Q1(a) and Q1(b)

The eight wave-only member scripts are in **[just wave](just%20wave/README.md)**. Run `python part1_results.py --case wave` for the separate drag/inertia peak magnitudes and KC diagnostics used in the report.

## Q1(d): Wave and current

The eight checked wave-and-current scripts are in **[wave and current](wave%20and%20current/README.md)**. They include the corrected red-diagonal origin and preserve the agreed integration limits. See that folder for the script list and Spyder instructions.

**Reporting status:** the final Part 1 tables report separate drag and inertia extrema. Total-force maxima and their phases/times in individual scripts remain provisional working outputs because of the component-specific integration limits. They are omitted from the report-facing summary.

## Checked results for Part 1

**Checked 1 December 2026:** all 16 member scripts reproduce the latest draft's Tables 3–7 to their displayed precision. The check includes 75 force/KC entries. [The Part 1 check](PART1_CHECK.md) maps every report row to its script and documents the actual limits, coordinates, numerical grids and limitations.

From the repository root:

```sh
python part1_results.py
python verify_part1.py
```

The first command runs wave-only, current-only and wave-current calculations without opening plots. The second compares the calculated results with the draft and saves [measured results and source hashes](results/part1_verified.json). Use `--case wave`, `--case current` or `--case wave-current` on the summary to select one section. `--json output.json` also saves its results. `part1c_current_only.py` calculates the four nonzero current-only cases separately.

For Part 2's whole-jacket search, use the separate [jacket-load-explorer repository](https://github.com/olgarozturk1/jacket-load-explorer). Do not add the individual Part 1 maxima to estimate a simultaneous jacket maximum.

## Naming convention

- `along_x` or `along_y` identifies the beam's orientation.
- `xz` or `yz` identifies the brace's plane.
- `force_x`, `force_y` or `force_z` identifies the force component.
- `from_w` means the contribution caused by vertical wave velocity; `from_u` means horizontal wave velocity.

Every main script includes drag, inertia and their simultaneous total. For the red brace, `forces_x_and_z` means both coordinate directions.

## The eight wave-only calculation scripts

The names identify the member orientation, output force direction and velocity contribution. The model assumptions are described below.

| Script | Member | Force output | Velocity dependence |
| --- | --- | --- | --- |
| [beam_along_y_force_x_from_u.py](just%20wave/beam_along_y_force_x_from_u.py) | Lower beam along y | Horizontal x | u and its horizontal acceleration; separate-component drag. |
| [beam_along_x_force_z_from_w.py](just%20wave/beam_along_x_force_z_from_w.py) | Lower beam along x | Vertical z | w and its acceleration; phase varies along x. |
| [beam_along_y_force_z_from_w.py](just%20wave/beam_along_y_force_z_from_w.py) | Lower beam along y | Vertical z | w and its acceleration; constant x. |
| [red_brace_xz_forces_x_and_z.py](just%20wave/red_brace_xz_forces_x_and_z.py) | Brace rising in +x, in the x-z plane | Horizontal x and vertical z | Normal velocity and acceleration projected from u and w. |
| [yellow_brace_yz_force_y_from_w.py](just%20wave/yellow_brace_yz_force_y_from_w.py) | Front yellow brace in the y-z plane | Horizontal y | w-only normal force, resolved into y. |
| [yellow_brace_yz_force_z_from_w.py](just%20wave/yellow_brace_yz_force_z_from_w.py) | Front yellow brace in the y-z plane | Vertical z | w-only normal force, resolved into z. |
| [yellow_brace_yz_force_x_from_u.py](just%20wave/yellow_brace_yz_force_x_from_u.py) | Yellow brace in the y-z plane | Horizontal x | u and its horizontal acceleration; separate-component drag. |
| [vertical_column_force_x_from_u.py](just%20wave/vertical_column_force_x_from_u.py) | Vertical column along z | Horizontal x | u and its acceleration. |

## Run a calculation

Install the required libraries once:

```sh
python -m pip install -r requirements.txt
```

Open a script in Spyder and press Run, or run it from this folder:

```sh
python "just wave/yellow_brace_yz_force_y_from_w.py"
python "just wave/yellow_brace_yz_force_z_from_w.py"
```

Results appear in the console and plots open in a window. Functions return N; tables and plots generally use kN. In the individual scripts, working total force means drag plus inertia at the same instant, followed by a search for the maximum. Those mixed-limit totals are not the assessed separate maxima in the report.

`index.html` is the standalone viewer: download it and open it in a browser. Its sliders illustrate velocity and force projections; they do not calculate wave-load maxima.

## Geometry, coordinates and model status

The viewer follows a 30 m by 30 m plan, 40 m water depth, brace elevations -35 m to +7 m, and a 42 m rise over a 30 m span. The origin is on the front-left column at SWL. +x points towards the back-left column and is the wave direction; +y points towards the front-right column; +z points upward.

The front yellow brace is at x = 0 and falls in +y, from `(0, 0, 7)` to `(0, 30, -35)`. For this geometry, the normal contribution from upward w points towards +y and +z.

### Yellow brace: separate the force caused by w into y and z

`yellow_brace_yz_force_y_from_w.py` reports the horizontal y component; `yellow_brace_yz_force_z_from_w.py` reports the vertical z component. Both drag and inertia are first calculated in the normal direction using the w-only scalar model, then resolved geometrically. Applying the lecture's separate-component treatment to the inclined brace is a modelling assumption.

With alpha = atan(42/30) = 54.4623 degrees, the positive unit normal for the front brace is `(0, sin(alpha), cos(alpha))`. For each of drag, inertia and their simultaneous total:

- `Fy_from_w = Fn_from_w * sin(alpha)` (horizontal, along y).
- `Fz_from_w = Fn_from_w * cos(alpha)` (vertical, along z).
- `Fx_from_w = 0` for this normal-force contribution.

The positive y and z peaks of each force term occur together because they are positive constant multiples of the same signed normal force. Drag and inertia have different peak phases. Using the saved parameters at x = 0, with w-drag integrated to SWL and vertical-acceleration inertia to the crest:

| Force caused by w | Maximum +y (kN) | Maximum +z (kN) | Local phase (degrees) |
| --- | ---: | ---: | ---: |
| Drag | 28.49 | 20.35 | 0.00 |
| Inertia | 20.29 | 14.49 | 270.00 |

The separate scripts plot y and z individually; their signs match the falling-y front brace in the viewer. At crest phase 90 degrees, inertia is **negative** in both directions. Equal positive peaks in this fixed-limit sweep occur at the trough, where the +6 m inertia cutoff includes water above the instantaneous surface. The report's magnitude notation does not remove this fixed-limit approximation.

**Phase reference:** both red-diagonal scripts now use the front-left-column origin: `x=(30/42)*(z+35)`. Their SWL crossing is at x=25 m, not x=0. The reference phase is `phi=omega*t` at the global origin, and local phase is `theta=phi-k*x`. Shifting the origin changes reported reference phases, not full-cycle force maxima.

### Separate-component drag assumption

The Morisons lecture (printed page 83) gives separate horizontal-cylinder drag terms proportional to `u*abs(u)` and `w*abs(w)`. The horizontal y-beam script uses that horizontal expression directly. For the yellow y-z brace, the calculation applies this separate-component treatment in the two directions normal to its axis:

- The x-force script integrates `0.5*rho*CD*D*u*abs(u)` along the member. The whole horizontal velocity u is normal to this brace; no extra angle projection is needed for the x force.
- The two w-force scripts use `wn = w*cos(alpha)` and calculate `wn*abs(wn)` before resolving the force into y and z.
- This deliberately neglects coupling between u and w in the drag magnitude. It is a stated approximation, not a consequence of the zero x projection of w alone.
- The red x-z brace has both u and w projected into the same normal direction; its signed normal velocity therefore still includes both.

The alternative vector-drag law would use `u*sqrt(u**2+(w*cos(alpha))**2)` for the yellow brace's x drag. In that law w affects the normal-speed magnitude even though its normal projection has no x component. That law is not used in the separate-component scripts here. Inertia is linear; the yellow brace's x inertia depends only on horizontal acceleration in either treatment.

The viewer illustrates projections rather than a drag calculation. Its full normal-speed display can include both u and w without implying that its separate force arrows implement the coupled drag law.

The scripts use prescribed component-specific fixed limits. The column and yellow x-force integrate u-drag to the crest and horizontal inertia to SWL. The yellow w-force integrates drag to SWL and vertical inertia to the crest. The red brace integrates both normal-velocity contributions to the crest, with horizontal-acceleration inertia cut off at SWL and vertical-acceleration inertia extending to the crest. The complete limits are listed in [the Part 1 check](PART1_CHECK.md). These are coursework approximations, not an instantaneous wetted-length model. Above-SWL evaluations extend the linear-wave kinematics.

Most scripts use rho = 1025 kg/m³, Cd = 1.2, Cm = 0.8, a = 6 m, k = 0.043 m⁻¹ and omega = 0.628 rad/s. The saved scripts themselves are the source of their parameter values.

The viewer demonstrates geometry and illustrative velocity/force components. Its sliders do not calculate wave-load maxima.

## Working together

Create a branch for a change, explain which assumptions or parameters changed, and compare results using the same coordinates, surface treatment and force component before merging.

