# Jacket wave loading

Our Part 1 calculations for the hydrodynamic loading coursework: drag, inertia and Keulegan–Carpenter numbers for individual jacket members under waves, current, and combined waves and current.

## Calculations

**[part1_results.py](part1_results.py) runs and summarises all Part 1 cases.** The individual member scripts are linked in the folders below.

| Report section | Calculation files | Run from the repository root |
| --- | --- | --- |
| Parts 1(a) and 1(b): waves only | [just wave](just%20wave/README.md) — eight member scripts | `python part1_results.py --case wave` |
| Part 1(c): current only | [part1c_current_only.py](part1c_current_only.py) | `python part1c_current_only.py` |
| Part 1(d): waves and current | [wave and current](wave%20and%20current/README.md) — eight member scripts | `python part1_results.py --case wave-current` |

[Calculation notes](PART1_CHECK.md) contain the member-to-file mapping, integration limits, numerical grids, KC definitions and result tables.

For whole-jacket loading in Part 2, see [jacket-load-explorer](https://github.com/olgarozturk1/jacket-load-explorer).

## Run the calculations

Install NumPy and Matplotlib, then run the summary:

```sh
python -m pip install -r requirements.txt
python part1_results.py
```

The summary prints separate drag and inertia peaks and KC values. Wave-only results are peak magnitudes; wave-current results include positive maxima and negative minima. Forces are reported in kN. Add `--json results.json` to save the summary.

To view a force history, open an individual member script in Spyder or run it directly, for example:

```sh
python "just wave/red_brace_xz_forces_x_and_z.py"
```

The optional `python verify_part1.py` command compares the calculated values with the report tables and writes [the results of those checks](results/part1_verified.json). The numerical model is described in the calculation notes.

## Geometry and coordinates

**[Open the structure viewer](https://jacket-structure-viewer.y655375436.chatgpt.site/)** to see the members, axes, velocities and force projections. The viewer illustrates the geometry; the Python files calculate the loads.

We use a 30 m × 30 m footprint and 40 m water depth. The origin is on the front-left column at still water level (SWL). The +x axis points towards the back-left column, +y towards the front-right column, and +z upwards. Waves and the Part 1 following current travel in +x.

- Lower beams are at z=-35 m; upper diagonal attachments are at z=+7 m.
- The red x-z diagonal rises from `(0,0,-35)` to `(30,0,+7)`, so `x=(30/42)*(z+35)`.
- The front yellow y-z diagonal falls from `(0,0,+7)` to `(0,30,-35)` and has constant x=0.
- Local wave phase is `theta=omega*t-k*x`; the reference phase is `omega*t` at the origin.

The filename identifies the member orientation and force component. For example, `beam_along_y_force_z_from_w.py` calculates the vertical force on a y-aligned beam from vertical wave motion. The red-diagonal file contains both x and z force components.

## Model and reporting

We use linear wave kinematics and signed Morison drag, with density 1025 kg/m³, drag coefficient 1.2 and inertia coefficient 0.8. Wave-only calculations use amplitude 6 m, rounded frequency 0.628 rad/s and wavenumber 0.043 m⁻¹. Part 1(d) adds a uniform 1.6 m/s following current, solves the current-modified dispersion relation and uses linearised material acceleration.

For beams and the yellow diagonal, we calculate drag separately in the two member-normal directions. For the red diagonal, horizontal and vertical velocities contribute to the same normal velocity before drag is evaluated. These component choices are explained in the [calculation notes](PART1_CHECK.md).

Part 1 uses fixed, component-dependent integration limits and extends linear kinematics above SWL where required. We report drag and inertia maxima separately. Some individual scripts also plot `Fd+Fi`; these mixed-limit histories are not used as simultaneous total-load maxima in the report. Part 2 uses the instantaneous wetted length to combine the member loads at a common phase.
