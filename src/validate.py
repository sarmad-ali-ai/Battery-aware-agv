"""
validate.py  --  Replays a plan and checks EVERY action and charging event (Member 1)
"""
from grid import RECHARGE


def validate_plan(problem, actions):
    """
    Returns (ok, message, trace) where trace is the list of (x, y, charge)
    states.  ok is True only if all actions are legal and the goal is reached.
    """
    state = problem.initial_state()
    trace = [state]
    for i, action in enumerate(actions):
        if action not in problem.actions(state):
            return False, f"step {i}: illegal action {action!r} in state {state}", trace
        state = problem.result(state, action)
        trace.append(state)
        if state[2] < 0:                              # cannot happen, but check
            return False, f"step {i}: negative battery", trace
        if action == RECHARGE and state[2] != problem.capacity:
            return False, f"step {i}: recharge did not fill the battery", trace
    if not problem.is_goal(state):
        return False, f"goal not reached, ended in {state}", trace
    return True, "ok", trace
