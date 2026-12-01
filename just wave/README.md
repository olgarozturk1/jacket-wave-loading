# Parts 1(a) and 1(b): waves only

We use these eight scripts for the individual-member force results in Tables 3 and 4. Each script calculates the signed drag and inertia histories; the report gives their separate peak magnitudes.

| Script | Member and force component |
| --- | --- |
| [vertical_column_force_x_from_u.py](vertical_column_force_x_from_u.py) | Vertical column: horizontal x force |
| [beam_along_y_force_x_from_u.py](beam_along_y_force_x_from_u.py) | Beam along y: horizontal x force |
| [beam_along_y_force_z_from_w.py](beam_along_y_force_z_from_w.py) | Beam along y: vertical z force |
| [beam_along_x_force_z_from_w.py](beam_along_x_force_z_from_w.py) | Beam along x: vertical z force |
| [red_brace_xz_forces_x_and_z.py](red_brace_xz_forces_x_and_z.py) | Red x-z diagonal: horizontal x and vertical z forces |
| [yellow_brace_yz_force_x_from_u.py](yellow_brace_yz_force_x_from_u.py) | Yellow y-z diagonal: horizontal x force from u |
| [yellow_brace_yz_force_y_from_w.py](yellow_brace_yz_force_y_from_w.py) | Yellow y-z diagonal: horizontal y force from w |
| [yellow_brace_yz_force_z_from_w.py](yellow_brace_yz_force_z_from_w.py) | Yellow y-z diagonal: vertical z force from w |

## Run

From the repository root:

```sh
python -m pip install -r requirements.txt
python part1_results.py --case wave
```

The summary gives force magnitudes in kN and KC values. Open any member script in Spyder to run its calculation and display its plots. Each script can also be run directly with Python.

## Model

The water depth is 40 m, wave amplitude 6 m, wavenumber 0.043 m⁻¹ and frequency 0.628 rad/s. Waves travel in +x. The red diagonal uses `x=(30/42)*(z+35)`; the front yellow diagonal is at x=0.

The [calculation notes](../PART1_CHECK.md) give the fixed limits for each force term, the numerical grids and the KC reference velocities. We use those fixed limits to estimate separate drag and inertia peaks. Mixed-limit total histories shown in the member scripts are not used as simultaneous total-load maxima in the report.

See the [main README](../README.md) for coordinates and running instructions, the [structure viewer](https://jacket-structure-viewer.y655375436.chatgpt.site/) for projections, and [wave and current](../wave%20and%20current/README.md) for Part 1(d).
