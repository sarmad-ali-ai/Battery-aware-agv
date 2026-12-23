# Project Report Template (4--8 pages)

> Replace bracketed placeholders like **[TODO: ...]**. Keep the report concise and focused on one clear research question.
> `[M1]`..`[M4]` = member who writes the section (delete these tags before submitting).

## Title and Authors

- **Title:** Battery-Aware AGV Navigation: BFS vs A* vs a Position-Only Baseline
- **Course / Topic:** AI2a --- Search
- **Team:** [TODO: names + student IDs of the 4 members]
- **Repository:** [TODO: GitHub URL]

## Abstract (≈ 150--250 words)  [M4, write LAST]

- **Problem:** [TODO]
- **Method:** [TODO]
- **Key results:** [TODO: use real numbers from results/summary.csv]
- **Main limitations:** [TODO]

## 1. Introduction  [M1]

- **Research question(s):**
  - RQ1: When does explicitly modelling the battery change the best feasible route?
  - RQ2: How much does A* reduce the search effort relative to BFS at different battery capacities?
  - RQ3: When the position-only baseline does find a feasible route, how many extra time steps does it need compared with the optimal battery-aware plan?
- **Contributions** (bullet list): [TODO: e.g. formalisation, BFS/A* on (x,y,charge), baseline, validation, experiments]

## 2. Related Work / Background  [M2]

- [TODO: 1 paragraph each: BFS and A* (Hart, Nilsson, Raphael 1968; Russell & Norvig, AIMA), energy/battery-aware routing of vehicles with charging stations, AGV routing in warehouses. Check every reference yourself.]
- [TODO: how our work differs: small discrete grid, deterministic, single recharge-to-full action, exact optimal search.]

## 3. Problem Definition  [M1]

- **Assumptions:** [TODO: grid W x H, 4-neighbourhood, deterministic, recharge = full, only at station, start with full battery]
- **Objective / cost function:** [TODO: minimise number of time steps; each move and each recharge costs 1]
- **Baselines (if any):** [TODO: position-only shortest path]

- **Hypotheses (write them BEFORE running the experiments, then confirm/refute in §6-§7):**
  - H1: [TODO e.g. the position-only baseline has a lower feasible rate than the battery-aware search for small/medium B, and the gap closes for large B]
  - H2: [TODO e.g. A* expands fewer nodes than BFS at every B, with the same plan cost]
  - H3: [TODO e.g. when the baseline is feasible it is almost always as short as the optimal plan (RQ3), because it only loses time by recharging when it is not needed]
  - (The grade does not depend on how many hypotheses are right; it depends on documenting whether they were confirmed or refuted.)

Formalisation: [TODO: state (x,y,charge); initial state; goal test; actions; transition model; cost; infeasibility detection (search space exhausted => no feasible route for that capacity)]

## 4. Method  [M2 + M3]

- **Approach overview:** [TODO]
- **Algorithms / models:** [M2: BFS, A*; M3: position-only baseline, plan validator]
- **Key design choices (and rationale):** [TODO: state includes charge; closed set; no recharge when full; goal test on generation (BFS) / expansion (A*)]
- **Admissibility / consistency of Manhattan distance:** [M2 TODO]
- **Why this heuristic and every other design choice:** [TODO: explain WHY each choice was made: Manhattan distance, charge in the state, recharge to full, map generator, number of seeds, range of B]
- **Hyperparameters / settings:** [TODO: W, H, shelf density, B values]

## 5. Experimental Setup  [M4]

- **Data / simulation environment:** [TODO: 8x8, density 0.2, 1 station, 30 seeds, start-goal distance >= 8]
- **Train/validation/test split (if relevant):** Not applicable (deterministic search, no learning).
- **Metrics (and why they answer the research question):** [TODO: feasible rate, total time steps, expanded nodes]
- **Protocol (number of runs, time limits, stopping criteria):** [TODO]
- **Hardware / runtime environment (optional but useful):** [TODO]

## 6. Results  [M4, figures by M3]

- **Main results:** [TODO: include plot_feasible_rate.png (RQ1), plot_expanded_nodes.png (RQ2), plot_baseline_overhead.png (RQ3), plot_time_steps.png]
- **Ablations / comparisons** (*ablation* = remove a component of the system to check its impact): [TODO: battery-aware vs position-only baseline; BFS vs A*]
- **Variability:** [TODO: plots show mean ± std / s.e. over the 30 seeds; comment on how large the variability is]
- **Failure cases / failure analysis:** [TODO: example_baseline_fail.png; unreachable cases for small B. For anything unexpected, explain WHY it happened]

Include at least one plot/table that directly addresses each research question.

## 7. Discussion  [all, M4 collects]

- What do the results mean for the research question(s)? [TODO]
- What behaviors surprised you? [TODO]
- **Hypotheses:** H1 [confirmed / refuted + evidence], H2 [...], H3 [...]
- **Limitations / threats to validity:** [TODO: small 8x8 grid, 1 station, random maps, 30 seeds, deterministic, full recharge in 1 step, no other robots, heuristic ignores the battery]

## 8. Conclusion  [M1]

- **Answer to RQ(s):** [TODO]
- **Key takeaway:** [TODO]

## Reproducibility Checklist  [M1]

- [ ] Public repository link included
- [ ] `README` includes setup (e.g. dependencies) + run instructions
- [ ] Each member has non-trivial commits
- [ ] Presentation slides
