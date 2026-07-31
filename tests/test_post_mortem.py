import unittest
from engine.post_mortem import run_post_mortem_analysis

class TestPostMortem(unittest.TestCase):
    def test_run_post_mortem_analysis_fixed_exit_hit(self):
        hit_row = {
            "TICKER": "BLZE",
            "OUTCOME": "HIT_BRANCH_A",
            "ENTRY_PRICE": 12.63,
            "FIXED_EXIT_PRICE": 13.65,
            "SECTOR_ETF_RETURN_PCT": 1.2,
            "PRIMARY_DISCLOSURE_DATE_ISO": "2026-07-28",
            "LOGGED_AT_UTC": "2026-07-29T12:00:00Z",
            "PRICE_SOURCE": "ROBINHOOD_MCP_LIVE_FEED"
        }
        res = run_post_mortem_analysis(hit_row)
        self.assertEqual(res["FIXED_EXIT_RETURN_PCT"], 8.08)
        self.assertEqual(res["FIXED_EXIT_CAR"], 6.88)
        self.assertTrue(res["WAS_MECHANISM_REASON"])

    def test_run_post_mortem_pessimistic_defaults_missing_benchmark(self):
        # BUG 1 FIX TEST: Missing sector return -> UNCOMPUTABLE
        row = {
            "TICKER": "FORM",
            "OUTCOME": "HIT_BRANCH_A",
            "ENTRY_PRICE": 95.10,
            "FIXED_EXIT_PRICE": 105.38
        }
        res = run_post_mortem_analysis(row)
        self.assertIsNone(res["FIXED_EXIT_CAR"])
        self.assertFalse(res["WAS_MECHANISM_REASON"])
        self.assertEqual(res["MECHANISM_ASSESSMENT"], "UNCOMPUTABLE_MISSING_SECTOR_BENCHMARK")
        self.assertEqual(res["PRICE_SOURCE"], "UNVERIFIED_MISSING_SOURCE")

    def test_run_post_mortem_pessimistic_defaults_missing_exit_price(self):
        # BUG 3 FIX TEST: Missing fixed exit price -> NOT_SCOREABLE
        row = {
            "TICKER": "VERA",
            "OUTCOME": "PENDING",
            "ENTRY_PRICE": 41.68
        }
        res = run_post_mortem_analysis(row)
        self.assertEqual(res["POST_MORTEM_STATUS"], "NOT_SCOREABLE_MISSING_FIXED_EXIT_PRICE")

if __name__ == "__main__":
    unittest.main()
