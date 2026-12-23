import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class InventoryTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.db = str(Path(folder.name) / "test.db")
        self.cli("add", "A", "Bolt", "10")

    def cli(self, *args, status=0):
        script = Path(__file__).with_name("inventory.py")
        result = subprocess.run(
            [sys.executable, str(script), "--db", self.db, *args],
            capture_output=True, text=True
        )
        self.assertEqual(result.returncode, status, result.stderr)
        return result.stdout

    def test_persistence(self):
        self.assertEqual(self.cli("list"), "A\tBolt\t10\n")

    def test_threshold(self):
        self.cli("move", "A", "-7")
        self.assertEqual(self.cli("low", "3"), "A\tBolt\t3\n")
        self.assertEqual(self.cli("low", "2"), "")

    def test_duplicate(self):
        self.cli("add", "A", "Nut", "9", status=1)
        self.assertEqual(self.cli("list"), "A\tBolt\t10\n")

    def test_overdraw(self):
        self.cli("move", "A", "-11", status=1)
        self.assertEqual(self.cli("list"), "A\tBolt\t10\n")

    def test_unknown_item(self):
        self.cli("move", "B", "1", status=1)

    def test_restock(self):
        self.cli("move", "A", "-10")
        self.cli("move", "A", "2")
        self.assertEqual(self.cli("list"), "A\tBolt\t2\n")
