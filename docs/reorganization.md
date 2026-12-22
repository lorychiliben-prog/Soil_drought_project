# Organization notes

Source: <https://github.com/lorychiliben-prog/Soil_drought_project.git>

Downloaded revision: `312105da231c631a93137aaab1f8de33e90cee57`.

All 25 original project files have been retained locally or consolidated. The source also tracked four local
Python environments (`.venv/`, `meddroughtpy/.venv/`, `python_class/`, and
`simulation_secheresse/venv/`) and macOS metadata. Those 51,478 entries are
excluded from the reorganized working tree. They remain in the downloaded Git
history. Recreate an environment using the dependency declarations instead of
reusing the original machine's binaries.

The original `Homeworks 21:10:2026` directory cannot be checked out on Windows
because its name contains colons. Its six files now live in
`class/homework/rainfall_2026_10_21/` with `.py` extensions: inspection showed
they are Python plotting scripts, despite their original `.png` names.

| Original location | New location |
| --- | --- |
| `application.py` | `apps/dashboard.py` |
| `simulation_secheresse/main.py` | `apps/api.py` |
| `meddroughtpy/*.py` | `src/meddroughtpy/` |
| `starter_demo.py` | `class/tutorials/monthly_balance.py` |
| `Math_tools.py` | `class/exercises/math_tools.py` |
| `main.py` | `class/exercises/multiplication_and_factorials.py` |
| `exercice_complexes.py` | `class/exercises/complex_numbers.py` |
| `find_drier_place function.py` | `class/exercises/find_drier_place.py` |
| `marseille_practice_2025.csv` | `class/data/marseille_practice_2025.csv` |
| `meddroughtpy/data/marseille_weather.csv` | `data/raw/marseille_weather.csv` |
| `Figure_1.png` | `class/figures/monthly_soil_balance.png` |
| `Homeworks 21:10:2026/*.png` (Python source) | `class/homework/rainfall_2026_10_21/*.py` |
| `Homeworks - Part 1.pages` | `class/homework/documents/homeworks_part_1.pages` |
| `python_test_results.pdf` | `class/homework/documents/python_test_results.pdf` |
| `Projet_Streamlit` (empty placeholder) | `class/homework/documents/projet_streamlit` |
| `meddroughtpy/requirements.txt` | `requirements.txt` (consolidated) |

The exact file mapping is in [reorganization.json](reorganization.json).
Tutorials, homework, basic exercises, and their practice data and plot are
grouped locally under `class/`. This directory is ignored and removed from
Git tracking; its paths in the mapping describe local files, not files supplied
by a fresh clone. Existing Git history still contains previously tracked class
material. No history rewrite is part of this cleanup.
The monthly demo's CSV path and the arithmetic exercise's broken imports were
updated for the new layout. During the initial organization, other original
source files, datasets, and binary artifacts were retained byte for byte.
Package markers, metadata, ignore rules,
and documentation were added; unfinished model functions were preserved.
The original model dependency list is now consolidated into the root
`requirements.txt`, which installs the dependencies declared in `pyproject.toml`.

To inspect an original text file without checking out its old path:

```sh
git show 312105da231c631a93137aaab1f8de33e90cee57:starter_demo.py
```

The reorganization and subsequent updates are recorded in focused commits.

## Initial organization verification

Checked with Python 3.12 on Windows:

- Editable package installation and imports passed.
- All 21 Python source files passed syntax parsing.
- The monthly demo ran from outside the repository, and its twelve calculated
  storage values stayed within the soil capacity.
- All six rainfall plotting scripts and all three basic exercise scripts ran.
- FastAPI request checks passed for the home route, simulation results,
  OpenAPI schema, and missing-field validation.
- Streamlit's application test passed for rendering, changing sliders, and
  pressing the simulation button.
- All 25 mapped original files were checked against the downloaded revision;
  22 had identical contents, two contained the documented path/import fixes,
  and the dependency list was consolidated into the root requirements file.

These checks do not complete or validate the unfinished daily model. A local
`.venv` was created for verification using the machine's existing scientific
Python packages plus the application dependencies. The setup instructions in
the README describe creating a fresh environment.

## Remote updates

Merged remote commit `9878da59` (`update plots`) into the reorganized package.
It adds monthly summaries, dry-day counting, plotting, and pipeline orchestration.
Package imports and data/output paths were adapted to the new layout, completed
functions no longer raise placeholder errors, and the isolated analysis example
runs only when invoked directly.

Pulled commit `96aa6bf9` (`update soil_water`) on 22 December 2026. Lorenzo's
daily water update now passes the four hand-calculated cases and the three-day
simulation trace. The weather loader remains unfinished. Negative rain/ET0 and
nonfinite water inputs still need explicit validation in the daily helper.
