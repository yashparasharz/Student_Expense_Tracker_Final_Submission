"""Basic automated tests for the Student Expense Tracker data logic."""
import csv
import os
import tempfile
import unittest
from unittest.mock import patch
import expense_tracker as app

class ExpenseTrackerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.test_file = os.path.join(self.temp.name, "expenses.csv")
        self.patch = patch.object(app, "DATA_FILE", self.test_file)
        self.patch.start()
        self.records = [
            {"expense_id":"1","date":"2026-11-24","amount":120.0,"category":"Food","description":"Lunch"},
            {"expense_id":"2","date":"2026-11-25","amount":45.0,"category":"Travel","description":"Metro"}
        ]

    def tearDown(self):
        self.patch.stop()
        self.temp.cleanup()

    def test_save_and_load(self):
        self.assertTrue(app.save_expenses(self.records))
        loaded = app.load_expenses()
        self.assertEqual(len(loaded), 2)
        self.assertAlmostEqual(loaded[0]["amount"], 120.0)

    def test_next_id(self):
        self.assertEqual(app.next_id(self.records), "3")

    def test_total_calculation(self):
        self.assertEqual(sum(r["amount"] for r in self.records), 165.0)

    def test_csv_header(self):
        app.save_expenses(self.records)
        with open(self.test_file, newline="", encoding="utf-8") as f:
            self.assertEqual(next(csv.reader(f)), app.FIELDS)

if __name__ == "__main__":
    unittest.main()
