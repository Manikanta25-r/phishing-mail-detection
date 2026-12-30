import csv
import tempfile
import unittest
from pathlib import Path

from email_analyzer.report_generator import create_csv_report


class ReportGeneratorTests(unittest.TestCase):
    def test_creates_report_and_sanitizes_formula_text(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "report.csv"
            create_csv_report([{
                "file": "sample.txt",
                "sender": "=1+1",
                "recipient": "me@example.com",
                "subject": "Hello",
                "date": "today",
                "status": "Inconclusive",
                "score": 1,
                "reasons": ["Check sender"],
            }], path)

            with path.open(encoding="utf-8-sig", newline="") as handle:
                row = next(csv.DictReader(handle))

            self.assertEqual(row["sender"], "'=1+1")
            self.assertEqual(row["status"], "Inconclusive")


if __name__ == "__main__":
    unittest.main()
