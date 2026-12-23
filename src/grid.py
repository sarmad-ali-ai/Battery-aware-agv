"""
grid.py  --  PROBLEM DEFINITION (Member 1)

Defines the battery-aware AGV navigation problem as a search problem.

State        : (x, y, charge)          charge = remaining battery units
Initial state: (start_x, start_y, capacity)   (full battery)
Goal test    : position == goal, with charge >= 0
Actions      : 'U','D','L','R' (4-neighbourhood move)  and  'C' (recharge)
Transition   : deterministic
                 move     -> new cell, charge - 1   (illegal if charge == 0,
                             if the cell is a shelf, or outside the grid)
                 recharge -> charge = capacity      (illegal if NOT on a station;
                             also illegal if the battery is already full,
                             because it would be a useless action)
Cost         : 1 per time step (moves and recharge both cost 1)
"""
import random
from dataclasses import dataclass, replace
from collections import deque

# action name -> (dx, dy).  y grows DOWNWARD (row index), like a matrix.
MOVES = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}
RECHARGE = "C"


@dataclass(frozen=True)
class Problem:
    width: int
    height: int
    shelves: frozenset      # set of (x, y) blocked cells
    stations: frozenset     # set of (x, y) charging cells
    start: tuple            # (x, y)
    goal: tuple             # (x, y)
    capacity: int           # B, battery capacity in discrete units

    # ---- search-problem interface -------------------------------------
    def initial_state(self):
        return (self.start[0], self.start[1], self.capacity)

    def is_goal(self, state):
        x, y, charge = state
        return (x, y) == self.goal and charge >= 0

    def in_bounds(self, x, y):
        return 0 <= x < self.width and 0 <= y < self.height

    def is_free(self, x, y):
        return self.in_bounds(x, y) and (x, y) not in self.shelves

    def actions(self, state):
        """Legal actions in `state`."""
        x, y, charge = state
        acts = []
        if charge > 0:
            for name, (dx, dy) in MOVES.items():
                if self.is_free(x + dx, y + dy):
                    acts.append(name)
        if (x, y) in self.stations and charge < self.capacity:
            acts.append(RECHARGE)
        return acts

    def result(self, state, action):
        """Deterministic transition. Raises ValueError if action is illegal."""
        if action not in self.actions(state):
            raise ValueError(f"Illegal action {action!r} in state {state}")
        x, y, charge = state
        if action == RECHARGE:
            return (x, y, self.capacity)
        dx, dy = MOVES[action]
        return (x + dx, y + dy, charge - 1)

    def step_cost(self, state, action):
        return 1

    def with_capacity(self, capacity):
        """Same map / start / goal but a different battery capacity."""
        return replace(self, capacity=capacity)


# ---------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------
def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def state_space_size(problem):
    """Upper bound on the number of states (x, y, charge)."""
    return problem.width * problem.height * (problem.capacity + 1)


def position_reachable(width, height, shelves, start, goal):
    """True if goal is reachable from start ignoring the battery."""
    seen = {start}
    queue = deque([start])
    while queue:
        x, y = queue.popleft()
        if (x, y) == goal:
            return True
        for dx, dy in MOVES.values():
            nx, ny = x + dx, y + dy
            if (0 <= nx < width and 0 <= ny < height
                    and (nx, ny) not in shelves and (nx, ny) not in seen):
                seen.add((nx, ny))
                queue.append((nx, ny))
    return False


def make_instance(seed, width=8, height=8, shelf_density=0.2,
                  n_stations=1, capacity=8, min_distance=8):
    """
    Build a reproducible random instance from a seed.
    Start, goal and stations are always on free cells and the goal is
    reachable from the start IGNORING the battery (so that infeasibility
    in the experiments is caused by the battery only).
    start and goal are at least `min_distance` apart (Manhattan), otherwise
    the battery would almost never matter.
    """
    rng = random.Random(seed)
    cells = [(x, y) for x in range(width) for y in range(height)]
    while True:
        shelves = {c for c in cells if rng.random() < shelf_density}
        free = [c for c in cells if c not in shelves]
        if len(free) < n_stations + 2:
            continue
        chosen = rng.sample(free, n_stations + 2)
        start, goal, stations = chosen[0], chosen[1], chosen[2:]
        if (manhattan(start, goal) >= min_distance
                and position_reachable(width, height, shelves, start, goal)):
            return Problem(width, height, frozenset(shelves),
                           frozenset(stations), start, goal, capacity)


def render_ascii(problem, path_cells=()):
    """Small text picture of the map (useful for debugging)."""
    rows = []
    on_path = set(path_cells)
    for y in range(problem.height):
        row = ""
        for x in range(problem.width):
            c = (x, y)
            if c == problem.start:
                row += "S"
            elif c == problem.goal:
                row += "G"
            elif c in problem.stations:
                row += "E"
            elif c in problem.shelves:
                row += "#"
            elif c in on_path:
                row += "*"
            else:
                row += "."
            row += " "
        rows.append(row)
    return "\n".join(rows)


if __name__ == "__main__":
    p = make_instance(seed=0)
    print(render_ascii(p))
    print("start", p.start, "goal", p.goal, "stations", set(p.stations))
