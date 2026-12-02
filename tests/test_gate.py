import contextlib
import importlib.util
import io
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "refund-status-ask" / "scripts" / "check.py"
EXAMPLE = ROOT / "skills" / "refund-status-ask" / "examples" / "input.json"


def load():
    spec = importlib.util.spec_from_file_location("gate_refund_status_ask", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class GateTests(unittest.TestCase):
    def test_example_passes(self):
        result = load().check(json.loads(EXAMPLE.read_text(encoding="utf-8")))
        self.assertTrue(result["pass"], result["violations"])

    def test_hard_rule(self):
        packet = {'records': 'Order 334. Refund amount 42 promised on 2026-02-25.',
 'anchor': 'refund amount',
 'fact': 'order 334',
 'draft': 'What is the status of the refund amount of 42, and can you add 20 more?'}
        result = load().check(packet)
        self.assertFalse(result["pass"])
        self.assertTrue(any("number" in item for item in result["violations"]), result["violations"])

    def test_cli_usage(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(load().main([]), 2)


if __name__ == "__main__":
    unittest.main()
