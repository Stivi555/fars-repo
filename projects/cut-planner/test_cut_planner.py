import subprocess
import sys
import unittest
from pathlib import Path

from cut_planner import plan


class CutTests(unittest.TestCase):
    def test_first_fit_after_sorting(self):
        bars = plan(10, [2, 6, 7])
        self.assertEqual([b.pieces for b in bars], [[7, 2], [6]])

    def test_exact_fit(self):
        self.assertEqual(plan(100, [48, 48], 2)[0].remaining, 0)

    def test_kerf_forces_second_bar(self):
        self.assertEqual(len(plan(100, [50, 50], 1)), 2)

    def test_oversized_with_kerf(self):
        with self.assertRaises(ValueError):
            plan(100, [100], 1)

    def test_invalid_inputs(self):
        for args in [(0, [1], 0), (10, [], 0), (10, [-1], 0),
                     (10, [0], 0), (10, [1], -1), (10, [2.5], 0)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                plan(*args)

    def test_material_balance(self):
        parts = [1200, 3200, 2600, 1200, 2750]
        bars = plan(6000, parts, 3)
        self.assertCountEqual([p for b in bars for p in b.pieces], parts)
        for bar in bars:
            self.assertGreaterEqual(bar.remaining, 0)
            self.assertEqual(sum(bar.pieces) + len(bar.pieces) * 3 + bar.remaining, 6000)

    def test_cli_rejects_bad_input(self):
        result = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("cut_planner.py")), "100", "-1"],
            capture_output=True
        )
        self.assertEqual(result.returncode, 2)
