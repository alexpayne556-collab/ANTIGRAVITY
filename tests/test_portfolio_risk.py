import unittest
from engine.portfolio_risk import calculate_zone_risk_position_size

class TestPortfolioRisk(unittest.TestCase):
    def test_calculate_zone_risk_position_size(self):
        # Account $100k, Entry Zone Upper $6.00, Falsifier Stop $5.00 (Risk $1.00/share)
        # Max risk = 2% of $100k = $2,000 -> 2,000 shares ($12,000 position)
        # ADV = 50,000 shares -> 10% ADV = 5,000 shares
        # Constraint = ACCOUNT_RISK_CAP (2,000 shares)
        res = calculate_zone_risk_position_size(100000.0, 6.00, 5.00, 50000)
        self.assertEqual(res["risk_per_share"], 1.00)
        self.assertEqual(res["max_shares"], 2000)
        self.assertEqual(res["max_dollar_amount"], 12000.0)
        self.assertEqual(res["total_dollar_risk_at_stop"], 2000.0)
        self.assertIn("ACCOUNT_RISK_CAP", res["constraint_applied"])

if __name__ == "__main__":
    unittest.main()
