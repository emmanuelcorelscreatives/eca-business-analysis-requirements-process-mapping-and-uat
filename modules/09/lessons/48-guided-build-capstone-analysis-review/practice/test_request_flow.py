"""Run from this directory with python3 -B -m unittest -v."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import unittest
from request_flow import evaluate

ROOT = Path(__file__).parent
CASES = json.loads((ROOT / "acceptance-cases.json").read_text())


class AcceptanceChecks(unittest.TestCase):
    def test_declared_cases(self):
        self.assertEqual(len(CASES), 16)
        self.assertEqual(len({c["id"] for c in CASES}), 16)
        for case in CASES:
            with self.subTest(case=case["id"], requirements=case["requirements"]):
                self.assertTrue(case["process"])
                self.assertTrue(set(case["requirements"]) <= {"R1", "R2", "R3", "R4"})
                record = copy.deepcopy(case["input"])
                self.assertEqual(evaluate(record), case["expected"])
                self.assertEqual(record, case["input"], "Keep original input evidence unchanged")

    def test_cli_from_unrelated_working_directory(self):
        expected = {
            "primary": "PRIMARY | SR-104 | CLOSED | routed=yes | activated=yes | audit=SR-104:approved",
            "invalid": "INVALID | SR-105 | REJECTED | reason=cost_center | routed=no | activated=no | audit=SR-105:rejected",
            "corrected": "CORRECTED | SR-105 | CLOSED | routed=yes | activated=yes | audit=SR-105:approved",
        }
        for label, output in expected.items():
            with self.subTest(label=label):
                result = subprocess.run([sys.executable, "-B", str(ROOT / "request_flow.py"), label],
                                        cwd=ROOT.parents[4], capture_output=True, text=True, timeout=5)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout.strip(), output)

    def test_cli_rejects_unknown_case(self):
        result = subprocess.run([sys.executable, "-B", str(ROOT / "request_flow.py"), "unknown"],
                                capture_output=True, text=True, timeout=5)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Choose one case", result.stderr)

    def test_invalid_to_corrected_changes_cost_center_only(self):
        invalid = json.loads((ROOT / "fixtures/invalid.json").read_text())
        corrected = json.loads((ROOT / "fixtures/corrected.json").read_text())
        self.assertEqual({k for k in invalid if invalid[k] != corrected[k]}, {"cost_center"})
        self.assertEqual(evaluate(invalid)["activated"], "no")
        self.assertEqual(evaluate(corrected)["activated"], "yes")

    def test_non_object_is_not_a_request(self):
        for value in ([], None, "request"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                evaluate(value)

    def test_each_required_text_field_missing_and_wrong_type(self):
        base = json.loads((ROOT / "fixtures/primary.json").read_text())
        for field in ("request_id", "requester", "service", "cost_center"):
            for value in (None, 5, [], "", "  "):
                record = dict(base, **{field: value})
                with self.subTest(field=field, value=value):
                    result = evaluate(record)
                    self.assertEqual(result["reason"], field)
                    self.assertEqual((result["disposition"], result["routed"], result["activated"]),
                                     ("REJECTED", "no", "no"))
            record = dict(base)
            del record[field]
            self.assertEqual(evaluate(record)["reason"], field)


if __name__ == "__main__":
    unittest.main()
