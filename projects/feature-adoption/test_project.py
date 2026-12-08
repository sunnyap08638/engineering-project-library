import json
import unittest
from pathlib import Path
from project import analyze


class ProjectTests(unittest.TestCase):
    def test_cases(self):
        for case in json.loads(Path(__file__).with_name("cases.json").read_text()):
            with self.subTest(case=case["name"]):
                if "error" in case:
                    with self.assertRaisesRegex(ValueError, case["error"]):
                        analyze(case["input"])
                else:
                    self.assertEqual(analyze(case["input"]), case["expected"])


if __name__ == "__main__":
    unittest.main()
