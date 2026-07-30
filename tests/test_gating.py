import unittest
from engine.gating import (
    calculate_cash_runway_quarters,
    evaluate_disqualification_gates,
    calculate_trailing_falsifier,
    apply_sector_concentration_guardrails
)

class TestGating(unittest.TestCase):
    def test_calculate_cash_runway_quarters(self):
        self.assertEqual(calculate_cash_runway_quarters(20.0, 5.0), 4.0)
        self.assertEqual(calculate_cash_runway_quarters(5.0, 10.0), 0.5)
        self.assertEqual(calculate_cash_runway_quarters(10.0, -1.0), float('inf'))

    def test_calculate_trailing_falsifier(self):
        # Entry $10.00, initial stop $9.00, ATR $0.50
        # Peak $10.50 (< 10% gain) -> Stop remains initial $9.00
        self.assertEqual(calculate_trailing_falsifier(10.0, 10.50, 0.50, 9.00), 9.00)
        
        # Peak $12.00 (>= 10% gain) -> Trailing stop = 12.00 - (1.5 * 0.50) = 11.25
        self.assertEqual(calculate_trailing_falsifier(10.0, 12.00, 0.50, 9.00), 11.25)

    def test_apply_sector_concentration_guardrails(self):
        candidates = [
            {"TICKER": "A1", "SECTOR": "BIOTECH"},
            {"TICKER": "A2", "SECTOR": "BIOTECH"},
            {"TICKER": "A3", "SECTOR": "BIOTECH"}, # Should be filtered out (max 1 per sector for 4 max * 0.40 = 1)
            {"TICKER": "B1", "SECTOR": "DEFENSE"},
            {"TICKER": "C1", "SECTOR": "SEMIS"}
        ]
        filtered = apply_sector_concentration_guardrails(candidates, max_sector_pct=0.40, max_total_propositions=4)
        biotech_count = sum(1 for c in filtered if c["SECTOR"] == "BIOTECH")
        self.assertLessEqual(biotech_count, 1)
        self.assertLessEqual(len(filtered), 4)

    def test_evaluate_disqualification_gates_pass(self):
        valid_ticker = {
            "TICKER": "RXT",
            "market_cap_m": 150.0,
            "cash_and_st_investments_m": 25.0,
            "quarterly_cash_burn_m": 5.0,
            "has_active_s3_atm": True,
            "has_primary_filing": True
        }
        is_passed, reason, enriched = evaluate_disqualification_gates(valid_ticker)
        self.assertTrue(is_passed)
        self.assertIn("PASSED", reason)
        self.assertEqual(enriched["FILING_STATUS"], "VERIFIED_PRIMARY_SOURCE")

if __name__ == "__main__":
    unittest.main()
