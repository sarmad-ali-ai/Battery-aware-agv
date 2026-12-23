import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from grid import Problem, make_instance, position_reachable, manhattan


def tiny(capacity=3):
    # 4x1 corridor: S . E G   (start x=0, station x=2, goal x=3)
    return Problem(4, 1, frozenset(), frozenset({(2, 0)}), (0, 0), (3, 0), capacity)


class TestGrid(unittest.TestCase):
    def test_initial_state_full_battery(self):
        self.assertEqual(tiny(3).initial_state(), (0, 0, 3))

    def test_move_consumes_one_unit(self):
        p = tiny(3)
        self.assertEqual(p.result((0, 0, 3), "R"), (1, 0, 2))

    def test_cannot_move_with_empty_battery(self):
        p = tiny(3)
        self.assertNotIn("R", p.actions((0, 0, 0)))

    def test_cannot_walk_into_wall_or_shelf(self):
        p = Problem(3, 1, frozenset({(1, 0)}), frozenset(), (0, 0), (2, 0), 5)
        self.assertNotIn("R", p.actions((0, 0, 5)))
        self.assertNotIn("L", p.actions((0, 0, 5)))

    def test_recharge_only_on_station(self):
        p = tiny(3)
        self.assertNotIn("C", p.actions((1, 0, 1)))
        self.assertIn("C", p.actions((2, 0, 1)))
        with self.assertRaises(ValueError):
            p.result((1, 0, 1), "C")

    def test_recharge_fills_battery(self):
        self.assertEqual(tiny(3).result((2, 0, 0), "C"), (2, 0, 3))

    def test_no_recharge_when_full(self):
        self.assertNotIn("C", tiny(3).actions((2, 0, 3)))

    def test_goal_test(self):
        p = tiny(3)
        self.assertTrue(p.is_goal((3, 0, 0)))
        self.assertFalse(p.is_goal((2, 0, 3)))

    def test_make_instance_is_reproducible(self):
        self.assertEqual(make_instance(5), make_instance(5))

    def test_instances_are_position_reachable_and_far(self):
        for seed in range(10):
            p = make_instance(seed)
            self.assertTrue(position_reachable(p.width, p.height, p.shelves, p.start, p.goal))
            self.assertGreaterEqual(manhattan(p.start, p.goal), 8)
            self.assertNotIn(p.start, p.shelves)

    def test_two_stations(self):
        p = make_instance(1, n_stations=2)
        self.assertEqual(len(p.stations), 2)
if __name__ == "__main__":
    unittest.main()
