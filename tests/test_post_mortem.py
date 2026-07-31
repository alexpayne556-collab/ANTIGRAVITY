import unittest
from engine.post_mortem import run_post_mortem_analysis

class TestPostMortem(unittest.TestCase):
    def test_run_post_mortem_analysis_fixed_exit_hit(self):
        hit_row = {
            "TICKER": "BLZE",
            "OUTCOME": "HIT_BRANCH_A",
            "ENTRY_PRICE": 12.63,
            "FIXED_EXIT_PRICE": 13.65, # +8.08% fixed exit return
            "SECTOR_ETF_RETURN_PCT": 1.2,
            "PRIMARY_DISCLOSURE_DATE_ISO": "2026-07-28",
            "LOGGED_AT_UTC": "2026-07-29T12:00:00Z"
        }
        res = run_post_mortem_analysis(hit_row)
        self.assertEqual(res["FIXED_EXIT_RETURN_PCT"], 8.08)
        self.assertEqual(res["FIXED_EXIT_CAR"], 6.88)
        self.assertTrue(res["WAS_MECHANISM_REASON"])

    def test_run_post_mortem_analysis_fixed_exit_loss(self):
        loss_row = {
            "TICKER": "VERA",
            "OUTCOME": "FALSIFIER_TRIGGERED",
            "ENTRY_PRICE": 41.68,
            "FIXED_EXIT_PRICE": 33.05, # -20.71% fixed exit return
            "SECTOR_ETF_RETURN_PCT": 0.8,
            "PRIMARY_DISCLOSURE_DATE_ISO": "2026-07-28",
            "LOGGED_AT_UTC": "2026-07-29T12:00:00Z"
        }
        res = run_post_mortem_analysis(loss_row)
        self.assertEqual(res["FIXED_EXIT_RETURN_PCT"], -20.71)
        self.assertFalse(res["WAS_MECHANISM_REASON"])

if __name__ == "__main__":
    unittest.main()
