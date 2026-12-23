# Battery-Aware AGV Navigation

AI2a -- Search project. An AGV (automated guided vehicle) must travel from a
start cell to a goal cell in a W x H warehouse grid with shelves. Every move
costs one battery unit and one time step; recharging at a charging station
restores the battery to its capacity B and costs one time step. A move is
illegal when the battery is empty.

We compare, over the state space `(x, y, remaining_charge)`:

* **BFS** (battery-aware, optimal in time steps),
* **A\*** with Manhattan distance (admissible and consistent),
* a **position-only baseline** (shortest path ignoring the battery, recharging
  only when the route happens to cross the station).

## Research questions

1. When does explicitly modelling the battery change the best feasible route?
2. How much does A\* reduce the search effort of BFS at different battery capacities?
3. When the position-only baseline does find a feasible route, how many extra time steps does it need compared with the optimal battery-aware plan?

## Team

| Member | GitHub | Main part |
|---|---|---|
| 1 | TODO | Problem definition and plan validator (`src/grid.py`, `src/validate.py`), report intro/problem/conclusion, repo owner |
| 2 | TODO | BFS and A\* (`src/search.py`), admissibility, related work |
| 3 | TODO | Position-only baseline and trajectory visualisation (`src/baseline.py`, `src/visualize.py`) |
| 4 | TODO | Experiments, plots, results, slides (`src/experiments.py`) |

## Installation

Requires Python 3.10 or newer.

```bash
git clone <REPO_URL>
cd <REPO_FOLDER>
python -m venv .venv
# Windows:   .venv\Scripts\activate
# Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python src/grid.py            # prints an example map
python -m unittest discover -s tests -v   # run all tests
python src/experiments.py     # runs all experiments, writes results/
```

Outputs in `results/`: `results.csv` (every run), `summary.csv` (means),
`plot_feasible_rate.png`, `plot_time_steps.png`, `plot_expanded_nodes.png`,
`example_astar.png`, `example_baseline_fail.png`.

Experiments are fully reproducible: maps are generated from fixed seeds 0..29.

## Repository layout

```
src/        grid.py  search.py  baseline.py  validate.py  visualize.py  experiments.py
tests/      unit tests (unittest)
results/    generated CSV and figures
report/     report.md (report template, 4-8 pages)
slides/     presentation outline
```
