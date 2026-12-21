import ast
import tempfile
import unittest
from pathlib import Path
from detect import summarize


class DetectionTests(unittest.TestCase):
    def test_synthetic_fixture(self):
        rows = {r["source"]: r for r in summarize("examples/synthetic_events.csv")}
        self.assertEqual(rows["lab-a"]["events"], 5)
        self.assertEqual(rows["lab-a"]["mean"], 10)
        self.assertEqual(rows["lab-a"]["deviation"], 0)
        self.assertGreater(rows["lab-b"]["deviation"], 0)
        self.assertEqual(rows["health-check"]["deviation"], 0)

    def test_single_event(self):
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory) / "events.csv"
            p.write_text("timestamp_s,source,destination\n0,a,b\n", encoding="utf-8")
            self.assertIsNone(summarize(p)[0]["mean"])

    def test_nonfinite_timestamp(self):
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory) / "events.csv"
            p.write_text("timestamp_s,source,destination\nnan,a,b\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                summarize(p)

    def test_original_lab_loopback_constant(self):
        tree = ast.parse(Path("trojan_lab.py").read_text(encoding="utf-8"))
        host = next(n.value for n in tree.body if isinstance(n, ast.Assign)
                    and any(isinstance(t, ast.Name) and t.id == "HOST" for t in n.targets))
        self.assertEqual(ast.literal_eval(host), "127.0.0.1")


if __name__ == "__main__":
    unittest.main()
