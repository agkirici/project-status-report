import csv, unittest
from datetime import date
from pathlib import Path
from status import classify, report


class StatusTest(unittest.TestCase):
    def test_groups(self):
        with open(Path(__file__).parent / "tasks.csv", newline="") as f:
            tasks = list(csv.DictReader(f))
        today = date(2026, 3, 10)
        self.assertEqual([classify(t, today) for t in tasks], ["Done", "Overdue", "Due this week", "Blocked", "Later"])
        self.assertIn("1 of 5 tasks done.", report(tasks, today))


if __name__ == "__main__":
    unittest.main()
