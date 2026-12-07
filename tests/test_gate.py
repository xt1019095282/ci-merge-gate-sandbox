from pathlib import Path
import unittest


class TestGate(unittest.TestCase):
    def test_expected_value(self):
        value = Path(__file__).resolve().parents[1] / "value.txt"
        self.assertEqual("expected", value.read_text(encoding="utf-8").strip())
