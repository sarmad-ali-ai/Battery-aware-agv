# Project Report Template (4--8 pages)

> Replace bracketed placeholders like **[TODO: ...]**. Keep the report concise and focused on one clear research question.
> `[M1]`..`[M4]` = member who writes the section (delete these tags before submitting).

## Title and Authors

- **Title:** Battery-Aware AGV Navigation: BFS vs A* vs a Position-Only Baseline
- **Course / Topic:** AI2a --- Search
- **Team:** [TODO: names + student IDs of the 4 members]
- **Repository:** https://github.com/sarmad-ali-ai/Battery-aware-agv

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
- **Contributions:**
  - A formalisation of battery-aware AGV navigation as a search problem over states (x, y, charge), with a validator that checks every action and recharge event.
  - Battery-aware BFS and A* (Manhattan heuristic, admissible and consistent) over the extended state space.
  - A position-only shortest-path baseline that ignores the battery, used to measure what battery modelling adds.
  - An experimental study over 30 seeded maps and battery capacities B = 3..12, measuring feasible rate, total time steps, expanded nodes and the extra cost of the baseline.

## 2. Related Work / Background  [M2]

- [TODO: 1 paragraph each: BFS and A* (Hart, Nilsson, Raphael 1968; Russell & Norvig, AIMA), energy/battery-aware routing of vehicles with charging stations, AGV routing in warehouses. Check every reference yourself.]
- [TODO: how our work differs: small discrete grid, deterministic, single recharge-to-full action, exact optimal search.]

## 3. Problem Definition  [M1]

- - **Assumptions:** The warehouse is a W x H grid (8 x 8 in our experiments) with fixed shelves. The AGV moves in the 4-neighbourhood and every move is deterministic. It starts with a full battery. Recharging is only possible on a charging station, restores the battery to full capacity B, and is not allowed when the battery is already full.
- **Objective / cost function:** Minimise the number of time steps. Every move and every recharge step costs 1.
- **Baselines (if any):** Position-only shortest path: follow the BFS route on (x, y) while ignoring the battery, recharge whenever the route passes a station, and mark the route infeasible if the battery runs out.

- **Hypotheses (write them BEFORE running the experiments, then confirm/refute in §6-§7):**
  - H1: The position-only baseline has a lower feasible rate than the battery-aware search for small and medium battery capacities, and the gap closes for large capacities.
  - H2: A* expands fewer nodes than BFS at every capacity, while both return plans of the same length.
  - H3: When the baseline is feasible, its plan is almost as short as the optimal plan; the difference comes only from unnecessary recharge steps.
  - (The grade does not depend on how many hypotheses are right; it depends on documenting whether they were confirmed or refuted.)

Formalisation: A state is (x, y, charge) with 0 <= charge <= B. The initial state is the start cell with charge B. The goal test is position = goal (with charge >= 0). The actions are U, D, L, R (legal if charge > 0 and the target cell is free) and C (legal only on a station with charge < B). A move goes to the neighbouring cell and decreases the charge by 1; C sets the charge to B. Every action costs 1. A problem is infeasible for a given B if the search exhausts all reachable states without reaching the goal. The state space has at most W * H * (B + 1) states.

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

- [x] Public repository link included
- [ ] `README` includes setup (e.g. dependencies) + run instructions
- [ ] Each member has non-trivial commits
- [ ] Presentation slides
