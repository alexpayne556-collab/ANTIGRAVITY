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
            "OUTCOME": "HIT_BRANCH_A",
            "SCORED_AT": "2026-07-30T17:00:00Z",
            "FAILURE_CATEGORY": "NONE_SUCCESSFUL_HIT",
            "LESSON": "Earnings beat and guidance raise confirmed institutional re-rating.",
            "RESOLUTION_DEADLINE": "2026-07-31"
        }
        is_clean, missing, repaired = validate_and_repair_row(clean_row)
        self.assertTrue(is_clean)
        self.assertEqual(len(missing), 0)
        self.assertEqual(repaired["TICKER"], "FORM")

    def test_validate_and_repair_row_stale_overdue(self):
        stale_row = {
            "ROW_ID": "ROW_OLD",
            "LOGGED_AT_UTC": "2026-07-20T12:00:00Z",
            "TICKER": "OLD_TICKER",
            "OUTCOME": "PENDING",
            "RESOLUTION_DEADLINE": "2026-07-25" # Passed deadline
        }
        is_clean, missing, repaired = validate_and_repair_row(stale_row)
        self.assertEqual(repaired["OUTCOME_STATUS"], "STALE_OVERDUE_RESOLUTION")
        self.assertIn("STALE ROW", repaired["AUDIT_WARNING"])

if __name__ == "__main__":
    unittest.main()
