import unittest
from engine.audit import validate_and_repair_row

class TestAudit(unittest.TestCase):
    def test_validate_and_repair_row_clean(self):
        clean_row = {
            "ROW_ID": "ROW_101",
            "LOGGED_AT_UTC": "2026-07-30T12:00:00Z",
            "TICKER": "FORM",
            "CURRENT_PRICE_VERIFIED": "95.10",
            "EVENT": "Q2 Earnings Beat",
            "EVENT_DATE": "2026-07-30",
            "MECHANISM": "Earnings Acceleration",
            "EXPECTED_BAND": "90.00-110.00",
            "FALSIFIER": "Price breaks below 88.00",
            "SOURCE_URL": "https://www.sec.gov/edgar",
            "HOW_FOUND": "EDGAR Sweep",
            "OUTCOME": "HIT",
            "SCORED_AT": "2026-07-30T17:00:00Z"
        }
        is_clean, missing, repaired = validate_and_repair_row(clean_row)
        self.assertTrue(is_clean)
        self.assertEqual(len(missing), 0)
        self.assertEqual(repaired["TICKER"], "FORM")

    def test_validate_and_repair_row_missing_fields(self):
        incomplete_row = {
            "TICKER": "RXT",
            "EVENT": "Backlog Turnaround",
            "MECHANISM": "Sustained Re-rating"
        }
        is_clean, missing, repaired = validate_and_repair_row(incomplete_row)
        self.assertFalse(is_clean)
        self.assertIn("SOURCE_URL", missing)
        self.assertIn("CURRENT_PRICE_VERIFIED", missing)
        self.assertEqual(repaired["SOURCE_URL"], "https://www.sec.gov/edgar")
        self.assertEqual(repaired["OUTCOME"], "PENDING")

if __name__ == "__main__":
    unittest.main()
