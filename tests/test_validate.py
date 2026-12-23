import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from grid import Problem
from validate import validate_plan


def corridor():
    # S . E . . G  (x = 0..5), station at x=2, battery capacity 3
    return Problem(6, 1, frozenset(), frozenset({(2, 0)}), (0, 0), (5, 0), 3)


class TestValidate(unittest.TestCase):
    def test_accepts_correct_plan(self):
        ok, msg, trace = validate_plan(corridor(), list("RRCRRR"))
        self.assertTrue(ok, msg)
        self.assertEqual(trace[-1], (5, 0, 0))

    def test_rejects_battery_exhaustion(self):
        ok, _, _ = validate_plan(corridor(), list("RRRRR"))   # 5 moves, 3 units
        self.assertFalse(ok)

    def test_rejects_recharge_away_from_station(self):
        ok, _, _ = validate_plan(corridor(), list("RC"))
        self.assertFalse(ok)

    def test_rejects_plan_that_stops_before_goal(self):
        ok, _, _ = validate_plan(corridor(), list("RR"))
        self.assertFalse(ok)


if __name__ == "__main__":
    unittest.main()
