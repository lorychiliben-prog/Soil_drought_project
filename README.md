# Soil drought project

Educational Python work on Mediterranean climate, soil water, and drought.
The repository includes a monthly plotting demo, a Streamlit parameter form,
a small FastAPI simulation, and an unfinished daily soil-water model.

## Layout

```text
apps/                   Streamlit dashboard and FastAPI application
data/raw/               Original monthly and daily weather CSV files
docs/                   Project notes and original coursework documents
examples/               Runnable monthly soil-water plotting demo
exercises/              Python basics and rainfall plotting exercises
reports/figures/        Original rendered soil-water plot
src/meddroughtpy/        Daily soil-water model and analysis scaffolding
pyproject.toml          Package metadata and dependency groups
requirements.txt        Install the package and both applications
```

## Setup

Use Python 3.9 or newer. From the repository root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Alternatively, activate the environment and use `python` for the commands below:

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
```

For only the model and plotting dependencies, install with
`python -m pip install -e .`. Individual applications can be added with
`python -m pip install -e ".[dashboard]"` or
`python -m pip install -e ".[api]"`. Dependency versions are currently unpinned,
matching the original project; this is not a locked environment.
The root `requirements.txt` is the single requirements file; it installs all
dependencies declared in `pyproject.toml`, including both applications.

## Run

Run these commands from the repository root with the environment active.

| Task | Command |
| --- | --- |
| Monthly CSV and soil-water plot | `python examples/monthly_balance.py` |
| Streamlit parameter form | `python -m streamlit run apps/dashboard.py` |
| FastAPI drought simulation | `python -m uvicorn apps.api:app --reload` |
| Multiplication and factorial exercise | `python -m exercises.multiplication_and_factorials` |
| Rainfall comparison exercise | `python -m exercises.find_drier_place` |
| Complex-number exercise | `python -m exercises.complex_numbers` |
| Rainfall plotting exercise | `python exercises/rainfall_2026_10_21/01_monthly_rainfall.py` |

The monthly demo reads its CSV relative to the script, so its data path also
works when launched from another directory. It displays a plot interactively.
The six rainfall plotting exercises are in `exercises/rainfall_2026_10_21/`;
they were Python source files incorrectly named `.png` in the original repository.
For a noninteractive smoke check in PowerShell, set `$env:MPLBACKEND = "Agg"`
before running it, then use `Remove-Item Env:MPLBACKEND` afterwards.

The dashboard records temperature and rainfall parameters and shows a success
message. It is not connected to the HTTP simulation. The HTTP application serves
`GET /` and `POST /simulate`, with interactive documentation at
<http://127.0.0.1:8000/docs>. An example request body is:

```json
{"duree": 10, "humidite_initiale": 50, "perte_eau_jour": 3}
```

## Data and current limitations

- `data/raw/marseille_practice_2025.csv` contains synthetic monthly practice
  values, not measured Marseille observations.
- `data/raw/marseille_weather.csv` contains the original daily weather table
  with `date`, `rain_mm`, `et0_mm`, and `temp_c` columns. Its provenance is not
  documented in the source repository.
- The daily package still contains `NotImplementedError` in data loading,
  the daily water update, analysis, plotting, and orchestration. The supplied
  simulation loop depends on the unfinished daily update and cannot yet run
  end to end. These are retained coursework tasks.
- The arithmetic exercise's factorial helper assumes a positive integer.
- The supplied applications retain their original behaviour; the HTTP model
  performs a simple linear moisture loss calculation.

See [the organization notes](docs/reorganization.md) for what moved and how the
original files can be recovered from Git history.
