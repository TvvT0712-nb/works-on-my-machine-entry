import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from main import LINE, write_entry


class EntryTest(unittest.TestCase):
    def test_line_within_gate_limits(self):
        self.assertTrue(1 <= len(LINE) <= 280)
        self.assertEqual(LINE.strip(), LINE)
        self.assertNotIn("\n", LINE)

    def test_line_is_agent_confession_on_subject(self):
        self.assertTrue(LINE.startswith("It works on my machine"))
        self.assertIn("context window", LINE)

    def test_write_entry_writes_exact_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "entry.txt"
            write_entry(target)
            self.assertEqual(target.read_text(encoding="utf-8"), LINE)


if __name__ == "__main__":
    unittest.main()
