import unittest
from engine.liquidity import calculate_max_position_size, evaluate_source_credibility

class TestLiquidity(unittest.TestCase):
    def test_calculate_max_position_size_adv_constrained(self):
        # Portfolio: $100k, Stock: $2.00, ADV: 10,000 shares
        # Equity limit (5% of $100k = $5,000) -> 2,500 shares
        # ADV limit (10% of 10,000 = 1,000 shares) -> 1,000 shares
        # Binding constraint = ADV limit (1,000 shares = $2,000)
        res = calculate_max_position_size(100000.0, 2.00, 10000)
        self.assertEqual(res["max_shares"], 1000)
        self.assertEqual(res["max_dollar_amount"], 2000.0)
        self.assertEqual(res["constraint_type"], "ADV_LIQUIDITY_CAP (10% ADV)")

    def test_calculate_max_position_size_equity_constrained(self):
        # Portfolio: $100k, Stock: $5.00, ADV: 100,000 shares
        # Equity limit (5% of $100k = $5,000) -> 1,000 shares
        # ADV limit (10% of 100,000 = 10,000 shares)
        # Binding constraint = Equity limit (1,000 shares = $5,000)
        res = calculate_max_position_size(100000.0, 5.00, 100000)
        self.assertEqual(res["max_shares"], 1000)
        self.assertEqual(res["max_dollar_amount"], 5000.0)
        self.assertEqual(res["constraint_type"], "EQUITY_RISK_CAP (5% Portfolio)")

    def test_evaluate_source_credibility(self):
        passed, score, reason = evaluate_source_credibility("SEC_EDGAR")
        self.assertTrue(passed)
        self.assertEqual(score, 1.0)

        passed, score, reason = evaluate_source_credibility("STOCK_PROMOTION_BLOG")
        self.assertFalse(passed)
        self.assertEqual(score, 0.0)
        self.assertIn("DISQUALIFIED", reason)

if __name__ == "__main__":
    unittest.main()
