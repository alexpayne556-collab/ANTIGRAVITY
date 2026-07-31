import unittest
from engine.sheets_bridge import get_google_sheet_csv_export_url, filter_active_propositions

class TestSheetsBridge(unittest.TestCase):
    def test_get_google_sheet_csv_export_url(self):
        url = get_google_sheet_csv_export_url("1qqYgMnJigOozGVped1LwkQqNRCEraxN4H42Wa_M-7O0", "Sheet1")
        self.assertIn("1qqYgMnJigOozGVped1LwkQqNRCEraxN4H42Wa_M-7O0", url)
        self.assertIn("gviz/tq?tqx=out:csv", url)

    def test_filter_active_propositions(self):
        sample_rows = [
            {"TICKER": "REPL", "OUTCOME": "PENDING", "LOGGED_AT_UTC": "2026-07-30T12:00:00Z"},
            {"TICKER": "EOSE", "OUTCOME": "HIT", "LOGGED_AT_UTC": "2026-07-30T12:00:00Z"},
            {"TICKER": "OLD_TICKER", "OUTCOME": "MISS", "LOGGED_AT_UTC": "2026-05-01T12:00:00Z"}
        ]
        result = filter_active_propositions(sample_rows, max_age_days=14)
        self.assertEqual(result["ACTIVE_PROPOSITIONS_COUNT"], 2)
        self.assertEqual(result["ARCHIVED_OUTDATED_COUNT"], 1)

if __name__ == "__main__":
    unittest.main()
