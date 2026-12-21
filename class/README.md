# Class material

Tutorials, homework, and introductory exercises are grouped here with their
practice data and supplied plot.

| Folder | Contents |
| --- | --- |
| `exercises/` | Doubling and factorial helpers, arithmetic, complex numbers, and rainfall comparison |
| `homework/rainfall_2026_10_21/` | Six plotting assignments: monthly rainfall, cumulative totals, dry months, soil water, seasonal rainfall, and a climate dashboard |
| `homework/documents/` | Original Pages homework, Python test results PDF, and the empty `projet_streamlit` placeholder |
| `tutorials/` | Monthly CSV-to-soil-water plotting demo |
| `data/` | Synthetic monthly Marseille practice data used by the demo |
| `figures/` | Original rendered monthly soil-water plot |

With the project's Python environment active, run these from the repository root:

```sh
python class/tutorials/monthly_balance.py
python class/exercises/multiplication_and_factorials.py
python class/exercises/find_drier_place.py
python class/exercises/complex_numbers.py
python class/homework/rainfall_2026_10_21/01_monthly_rainfall.py
```

Each of the six rainfall homework scripts can be run the same way. Plotting
scripts display their figures interactively. The monthly tutorial finds its
practice CSV relative to its own location.

The rainfall homework originally had `.png` filenames even though the files
contained Python code. Their contents are preserved with `.py` extensions.
