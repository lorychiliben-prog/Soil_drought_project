# Soil drought project

Educational Python work on Mediterranean climate, soil water, and drought.
The repository includes a Streamlit parameter form, a small FastAPI simulation,
and a daily soil-water model whose weather loader is still unfinished.

## Layout

```text
apps/                   Streamlit dashboard and FastAPI application
data/raw/               Daily weather CSV file for the project model
docs/                   Project organization notes and file mapping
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
| Streamlit parameter form | `python -m streamlit run apps/dashboard.py` |
| FastAPI drought simulation | `python -m uvicorn apps.api:app --reload` |
| Daily pipeline, after completing the loader | `python -m meddroughtpy.main` |

The dashboard records temperature and rainfall parameters and shows a success
message. It is not connected to the HTTP simulation. The HTTP application serves
`GET /` and `POST /simulate`, with interactive documentation at
<http://127.0.0.1:8000/docs>. An example request body is:

```json
{"duree": 10, "humidite_initiale": 50, "perte_eau_jour": 3}
```

## Data and current limitations

- `data/raw/marseille_weather.csv` contains the original daily weather table
  with `date`, `rain_mm`, `et0_mm`, and `temp_c` columns. The supplied project
  presentation identifies its 366 records for 2024 as synthetic teaching data,
  rather than measured Marseille observations.
- The weather loader still raises `NotImplementedError`. The daily water
  update, simulation loop, monthly summaries, dry-day counting, plotting,
  and orchestration are implemented. The pipeline uses
  `data/raw/marseille_weather.csv` and writes results to `outputs/` once the
  loader is completed.
- The daily update still needs checks for negative rainfall or ET0 and
  nonfinite inputs. Validate these before exposing arbitrary user scenarios.
- The supplied applications retain their original behaviour; the HTTP model
  performs a simple linear moisture loss calculation.

See [the organization notes](docs/reorganization.md) for what moved and how the
original files can be recovered from Git history.

Teaching materials are kept locally under `class/`, which Git ignores. They
are excluded from project commits and are not needed to run the applications.
